"""Watches a queue of evaluations and stops all of it at the first flaw, so a fault costs minutes and not the runs after it.

python -I checks/guard.py watch             until a flaw, or the queue is over. Says which, and ends
python -I checks/guard.py look <run> ...    what it would say of these runs, stopping nothing

A flaw: a step that failed or lost an item; one answer in ten cut off while thinking, once there are ten; a warning or error from LM Studio nobody
has explained; a store or Docker down; Windows nearly out of memory; a second model loaded; a result that contradicts its settings; nothing
written for 45 minutes. What was finished is kept, and the queue's own command carries on from there.
A model in SKIPPABLE that is too slow, doesn't load or takes too much memory isn't a flaw: it is left out, and the queue goes on.
"""
import collections, ctypes, datetime as dt, glob, importlib.util, json, os, re, subprocess, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, '.tools', 'overnight', 'log.txt')
STORES = ('postgres-server', 'redis', 'temporal')
TOKENS = re.compile(r'"(?:reasoningTokens|reasoning_tokens|thinkingTokens)": ?(\d+)')
TROUBLE = re.compile(r'exit [1-9]|not planned|NOT committed|PROBLEM|not checked|nothing staged|looks like a secret')
# New here, and not known to fit.
SKIPPABLE = ('inkling-2-mini', 'nemotron-labs-cascade-3-30b-a3b', 'nemochonk-nano-95b-a7b-preview')
WONT_LOAD = re.compile(r'load|memory|vram|alloc|slow|tok/s', re.I)
MEMORY_GB_LEFT, QUIET_MINUTES, CUT_SHARE, CUT_FROM = 2.5, 45, 0.10, 10

spec = importlib.util.spec_from_file_location('lmstudio', os.path.join(ROOT, 'checks', 'lmstudio.py'))
lm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lm)


def read(path, start=0):
    with open(path, 'rb') as f:
        f.seek(start)
        return f.read().decode('utf-8', 'replace')


def steps(run):
    """Steps that ended any way but done. A ledger half-written is read again next time."""
    try:
        ledger = json.loads(read(os.path.join(ROOT, 'runs', run, 'ledger.json')))
    except (OSError, ValueError):
        return []
    return [f"{name} {'lost an item' if s['state'] == 'incomplete' else 'failed'}" for name, s in ledger['steps'].items() if s['state'] in ('failed', 'incomplete')]


def load_problem(run):
    try:
        loads = json.loads(read(os.path.join(ROOT, 'runs', run, 'ledger.json'))).get('loads', [])
    except (OSError, ValueError):
        return None
    return next((str(x['problem'])[:200] for x in loads if x.get('problem')), None)


def about(model, text):
    return re.sub(r'^nvidia-', '', model) in text


def cut_off(run):
    """Tests whose answers keep using all their thinking room."""
    try:
        plan = json.loads(read(os.path.join(ROOT, 'runs', run, 'plan.json')))
    except (OSError, ValueError):
        return []
    found, rooms = [], {(i['role'], i['configuration']): i['sampling'].get('thinking_budget_tokens') for i in plan['items']}
    groups = collections.defaultdict(list)
    for path in glob.glob(os.path.join(ROOT, 'artifacts', '*', '*', run, '**', '*.json*'), recursive=True):
        role, _, _, test = os.path.relpath(path, os.path.join(ROOT, 'artifacts')).split(os.sep)[:4]
        name = os.path.basename(path)
        # The model's own answers, and not those of the judge that graded it.
        if re.match(r'(judge|judged|verdicts|results|run)[-.]', name) or role.startswith('extract') and name.startswith(('_judge', '_calls')):
            continue
        room = rooms.get((role, test), 32768 if role in ('ifeval', 'gpqa-diamond') else None)
        if room:
            groups[role, test, room] += [int(n) for n in TOKENS.findall(read(path))]
    for (role, test, room), used in groups.items():
        cut = sum(n >= 0.99 * room for n in used)
        if len(used) >= CUT_FROM and cut >= CUT_SHARE * len(used):
            found.append(f'{role} {test}: {cut} of {len(used)} answers cut off while thinking, at {room:,} tokens')
    return found


def memory_left():
    class Status(ctypes.Structure):
        _fields_ = [('length', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in ('ram', 'ram_left', 'limit', 'left', 'v', 'v_left', 'x')]
    s = Status()
    s.length = ctypes.sizeof(s)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s))
    return s.left / 2 ** 30


def stores_down():
    done = subprocess.run(['docker', 'ps', '--format', '{{.Names}}'], capture_output=True, text=True, timeout=60)
    if done.returncode:
        return ['Docker is not answering']
    return [f'{s} is down' for s in STORES if f'continuum-{s}' not in done.stdout]


def loaded():
    try:
        with urllib.request.urlopen('http://127.0.0.1:1234/api/v0/models', timeout=10) as r:
            return [m['id'] for m in json.load(r)['data'] if m.get('state') == 'loaded' and m.get('type') != 'embeddings']
    except OSError:
        return None


def unexplained(events):
    return [f'LM Studio {level}: {text[:220]}' for _, level, text in events if not (lm.explain(text) and lm.slug((re.match(r'\[([^\]]+)\]', text) or [None, None])[1]))]


def leave_out(model, reason):
    """Ends what the queue is running for one model, so it goes on to the next."""
    script = f"Get-CimInstance Win32_Process | Where-Object {{ ($_.ExecutablePath -like '*\\continuum-evals\\.tools\\*') -and ($_.CommandLine -match 'model-eval (run|describe)') }} | ForEach-Object {{ Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }}"
    subprocess.run(['powershell.exe', '-NoProfile', '-Command', script], capture_output=True, timeout=90)
    with open(QUEUE, 'a', encoding='utf-8') as f:
        f.write(f'{dt.datetime.now():%H:%M:%S} {model}: left out by the guard, {reason[:200]}\n')


def stop_everything(reason):
    """The queue first, so nothing new starts; then what it was running. Never Continuum's own programs."""
    script = r"""
$all = Get-CimInstance Win32_Process
$queue = $all | Where-Object { $_.Name -eq 'bash.exe' -and $_.CommandLine -match 'overnight/fresh\.sh' }
$queue | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep -Milliseconds 500
Get-CimInstance Win32_Process | Where-Object { ($_.ExecutablePath -like '*\continuum-evals\.tools\*') -or ($_.Name -match '^(node|python)\.exe$' -and $_.CommandLine -match 'continuum-evals' -and $_.CommandLine -notmatch 'guard\.py') } |
  ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue; $_.Name }
"""
    subprocess.run(['powershell.exe', '-NoProfile', '-Command', script], capture_output=True, timeout=90)
    running = subprocess.run(['docker', 'ps', '-q', '--filter', 'name=codegen-'], capture_output=True, text=True).stdout.split()
    if running:
        subprocess.run(['docker', 'kill', *running], capture_output=True)
    with open(QUEUE, 'a', encoding='utf-8') as f:
        f.write(f"{dt.datetime.now():%H:%M:%S} halted by the guard: {re.sub(r' (end:|stopping)', r'_\1', reason)[:300]}\n")


def watch():
    queue_at = os.path.getsize(QUEUE)
    # The run that was already going when the guard started is watched as well.
    runs = re.findall(r'(\d{8}-\d+) started', read(QUEUE))[-1:]
    log_at = {p: os.path.getsize(p) for p in glob.glob(lm.LOGS)}
    two, asks, left_out = 0, 0, {}
    print('watching', *runs, flush=True)
    while True:
        time.sleep(15)
        asks += 1
        said = read(QUEUE, queue_at)
        runs += [r for r in re.findall(r'(\d{8}-\d+) started', said) if r not in runs]
        # The last model named in the log is the one being worked on, described or run.
        now = re.findall(r' ([a-z][a-z0-9.\-]+): ' + re.escape(runs[-1]) + ' started', read(QUEUE))[-1:] if runs else []
        now = now[0] if now else None
        if now in SKIPPABLE and now not in left_out and (why := load_problem(runs[-1])):
            left_out[now] = why
        for line in said.split('\n'):
            m = re.search(r' ([a-z][a-z0-9.\-]+): (describe exit [1-9].*|not planned.*)', line)
            if m and m[1] in SKIPPABLE:
                left_out.setdefault(m[1], m[2])
        flaws = [line.strip()[:260] for line in said.split('\n') if TROUBLE.search(line) and not any(about(m, line) for m in left_out)]
        flaws += [f for r in runs[-1:] for f in steps(r) if now not in left_out]
        events = []
        for p in glob.glob(lm.LOGS):
            text = read(p, log_at.get(p, 0))
            # The newest lines wait for the next pass, so a warning is never read without its message.
            text = text[:text.rfind('\n', 0, max(text.rfind('\n'), 0)) + 1]
            text = re.sub(r'[^\n]*\[(WARN|ERROR)\]\s*\n$', '', text)
            log_at[p] = log_at.get(p, 0) + len(text.encode('utf-8'))
            events += lm.parse(text)
        for flaw in unexplained(events):
            new = next((m for m in SKIPPABLE if about(m, flaw)), None)
            if new and (new in left_out or WONT_LOAD.search(flaw)):
                left_out.setdefault(new, flaw)
            else:
                flaws.append(flaw)
        if memory_left() < MEMORY_GB_LEFT:
            short = f'Windows has {memory_left():.1f} GB of memory left to give'
            if now in SKIPPABLE and now not in left_out:
                left_out[now] = short
                leave_out(now, short)
            elif now not in left_out:
                flaws.append(short)
        if asks % 4 == 0:
            flaws += [f for r in runs[-1:] for f in cut_off(r)] + stores_down()
            models = loaded()
            two = two + 1 if models and len(models) > 1 else 0
            if two > 1:
                flaws.append(f'more than one model is loaded: {", ".join(models)}')
            newest = max((os.path.getmtime(p) for d in ('runs', 'artifacts') for p in glob.glob(os.path.join(ROOT, d, '**', f'{runs[-1]}*', '**'), recursive=True)), default=time.time()) if runs else time.time()
            if time.time() - max(newest, os.path.getmtime(QUEUE)) > 60 * QUIET_MINUTES:
                flaws.append(f'nothing written for {QUIET_MINUTES} minutes')
        if flaws:
            stop_everything(flaws[0])
            print('STOPPED EVERYTHING', *flaws[:8], sep='\n')
            return 1
        if re.search(r' (end:|stopping)', said):
            print('QUEUE OVER, no flaw', f'left out: {left_out}', said[-600:], sep='\n')
            return 0


if __name__ == '__main__':
    if sys.argv[1:2] == ['watch']:
        sys.exit(watch())
    if sys.argv[1:2] == ['look'] and sys.argv[2:]:
        for r in sys.argv[2:]:
            print(r, steps(r) + cut_off(r) or 'nothing wrong')
        print('now:', stores_down() or 'stores up', '|', loaded(), '|', f'{memory_left():.1f} GB of memory left')
        sys.exit()
    print(__doc__)
