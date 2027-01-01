"""Reads what LM Studio logged while a run was working, and records the thinking level each result really had.

python -I checks/lmstudio.py <run> [<run> ...]   those runs' logs, then every result
python -I checks/lmstudio.py --all               every run with a ledger

Writes runs/<run>/lmstudio-log.json, and adds the applied level to models/ and results/eee/. What was asked for stays as it was sent.
Exit 1: a warning or error nobody has explained, a model missing from thinking.json, or a result whose thinking contradicts it.
Run it after `continuum model-eval grade` or `card`, which rewrite the cards. Running it twice changes nothing.
"""
import datetime as dt, glob, json, os, re, sys
from json.decoder import scanstring

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(os.path.expanduser('~'), '.lmstudio', 'server-logs', '*', '*.log')
HEAD = re.compile(r'^\[?(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\]?\s*\[(WARN|ERROR)\](.*)')
FELL_BACK = re.compile(r"Reasoning setting '(\w+)' is not supported by model .*Falling back to reasoning setting '(\w+)'")
DROPPED = re.compile(r"No valid custom reasoning fields found in model .*Reasoning setting '(\w+)' cannot be converted")
WS = re.compile(r'\s*')
OPEN, CLOSE = '<!-- thinking-level: checks/lmstudio.py -->', '<!-- /thinking-level -->'

with open(os.path.join(ROOT, 'checks', 'thinking.json'), encoding='utf-8') as f:
    LEVELS = json.load(f)['models']


def slug(name):
    """The name in thinking.json for an id, a folder or a hub name; None when it isn't there."""
    n = re.sub(r'^nvidia-', '', (name or '').split('/')[-1].lower())
    return max((k for k in LEVELS if n == k or n.startswith(k + '-')), key=len, default=None)


def applied(model, asked):
    """The level a model ran at, or None when nothing was asked and its thinking can be set."""
    level = LEVELS[model]
    if asked is None:
        return level['on'] if level.get('always') else None
    return level['off'] if asked in ('none', 'off') else level['on']


# --- LM Studio's log ---------------------------------------------------------------------------------------------------

def parse(text):
    lines = text.split('\n')
    for i, line in enumerate(lines):
        m = HEAD.match(line)
        if m:
            message = m[3].strip() or (lines[i + 1].strip() if i + 1 < len(lines) else '')
            yield dt.datetime.fromisoformat(m[1]), m[2], message


def explain(message):
    """(kind, asked, applied by LM Studio), or None for a message nobody has explained."""
    if m := FELL_BACK.search(message):
        return 'level not offered', m[1], m[2]
    if m := DROPPED.search(message):
        return 'setting dropped', m[1], None
    return None


def local(stamp):
    return dt.datetime.fromisoformat(re.sub(r'(\.\d{6})\d+', r'\1', stamp).replace('Z', '+00:00')).astimezone().replace(tzinfo=None)


def check_log(run, events, first_logged):
    with open(os.path.join(ROOT, 'runs', run, 'ledger.json'), encoding='utf-8') as f:
        ledger = json.load(f)
    steps = [(local(s['startedAt']).replace(microsecond=0), local(s['finishedAt']), name)
             for name, s in ledger['steps'].items() if s.get('startedAt') and s.get('finishedAt')]
    steps += [(local(x['startedAt']).replace(microsecond=0), local(x['finishedAt']), 'load ' + x['load']['model'])
              for x in ledger.get('loads', []) if x.get('startedAt') and x.get('finishedAt')]
    found, problems = {}, []
    if not steps:
        return ['no finished step to check']
    if first_logged is None or min(s[0] for s in steps) < first_logged:
        problems.append("LM Studio's log no longer reaches back to the start of this run")
    for at, level, message in events:
        during = [name for start, end, name in steps if start <= at <= end]
        if not during:
            continue
        model = re.match(r'\[([^\]]+)\]', message)
        known = explain(message)
        text = message if known else re.sub(r'\d{3,}|[0-9a-f]{12,}', '#', message)[:400]
        entry = found.setdefault((level, text), {
            'level': level, 'model': model[1] if model else None, 'message': text, 'explained': known[0] if known else None,
            'asked': known[1] if known else None, 'ranAt': None, 'count': 0, 'first': str(at), 'last': None, 'steps': []})
        if known:
            name = slug(entry['model'])
            if name is None:
                entry['explained'] = None
            else:
                entry['ranAt'] = applied(name, known[1])
        entry['count'] += 1
        entry['last'] = str(at)
        entry['steps'] += [n for n in during if n not in entry['steps']]
    for e in found.values():
        if not e['explained']:
            problems.append(f"{e['count']}x {e['level']} {e['message'][:200]}")
    out = {'run': run, 'steps': len(steps), 'unexplained': sum(not e['explained'] for e in found.values()),
           'complete': not any('no longer reaches' in p for p in problems), 'messages': list(found.values())}
    save(os.path.join(ROOT, 'runs', run, 'lmstudio-log.json'), json.dumps(out, indent=2, ensure_ascii=False) + '\n')
    print(f"{run}: {len(steps)} steps, {sum(e['count'] for e in found.values())} warnings of {len(found)} kinds, {out['unexplained']} unexplained")
    return [f'{run}: {p}' for p in problems]


# --- The results -------------------------------------------------------------------------------------------------------

def scan(t, i, path, out):
    """Parses the JSON value at i and records where every key and value is, so an edit leaves the rest byte for byte."""
    if t[i] == '{':
        obj, i = {}, WS.match(t, i + 1).end()
        keys = {}
        out.append((path, obj, keys))
        while t[i] != '}':
            at = i
            key, i = scanstring(t, i + 1)
            i = WS.match(t, WS.match(t, i).end() + 1).end()
            start = i
            obj[key], i = scan(t, i, path + (key,), out)
            keys[key] = (at, start, i)
            i = WS.match(t, i).end()
            if t[i] == ',':
                i = WS.match(t, i + 1).end()
        return obj, i + 1
    if t[i] == '[':
        items, i = [], WS.match(t, i + 1).end()
        while t[i] != ']':
            item, i = scan(t, i, path + (len(items),), out)
            items.append(item)
            i = WS.match(t, i).end()
            if t[i] == ',':
                i = WS.match(t, i + 1).end()
        return items, i + 1
    return json.JSONDecoder().raw_decode(t, i)


def put(edits, t, keys, before, name, value):
    """Sets a field beside another, in the file's own layout."""
    text = json.dumps(value)
    if name in keys:
        _, start, end = keys[name]
        if t[start:end] != text:
            edits.append((start, end, text))
    else:
        at = keys[before][0]
        indent = t[t.rfind('\n', 0, at):at] if '\n' in t[:at] else ''
        edits.append((at, at, f'"{name}": {text},' + (indent if not indent.strip() else '')))


def rewrite(path, t, edits):
    for start, end, text in sorted(edits, reverse=True):
        t = t[:start] + text + t[end:]
    if edits:
        json.loads(t)
        save(path, t)
    return bool(edits)


def stamp_model_file(path, problems):
    t = load(path)
    out, edits, rows = [], [], []
    root, _ = scan(t, WS.match(t, 0).end(), (), out)
    for where, obj, keys in out:
        if not isinstance(obj.get('sampling'), dict):
            continue
        name = next((o.get(k) for k in ('answeredBy', 'requestedId', 'model') for w, o, _ in sorted(out, key=lambda x: -len(x[0]))
                     if where[:len(w)] == w and isinstance(o.get(k), str)), None)
        model, asked = slug(name), obj['sampling'].get('reasoning_effort')
        if model is None:
            problems.append(f'{rel(path)}: {name} is not in checks/thinking.json')
            continue
        level = applied(model, asked)
        if level is not None:
            put(edits, t, keys, 'sampling', 'thinkingApplied', level)
        if where == ('settings',) and 'role' in root:
            thought = ((root.get('times') or {}).get('thinkingMs') or {}).get('value') or (root.get('cost') or {}).get('reasoningTokensP95') or 0
            if level == 'off' and thought or level not in ('off', 'not settable', None) and not thought and root.get('times'):
                problems.append(f'{rel(path)}: ran at {level}, but its answers say it {"thought" if thought else "did not think"}')
            rows.append((root['role'], root['configuration'], asked, level))
    return rewrite(path, t, edits), rows


def stamp_report(path, problems):
    t = load(path)
    out, edits = [], []
    scan(t, WS.match(t, 0).end(), (), out)
    at = {w: o for w, o, _ in out}
    for where, obj, keys in out:
        if where[-1:] == ('additional_details',) and 'judges' in where:
            info = at[where[:-1]].get('model_info') or at[where[:-1]]
            name = info.get('id') or info.get('name')
        elif where[-2:] == ('generation_config', 'additional_details'):
            name = os.path.basename(os.path.dirname(path))
        else:
            continue
        model, asked = slug(name), obj.get('reasoning_effort')
        if model is None:
            problems.append(f'{rel(path)}: {name} is not in checks/thinking.json')
            continue
        level = applied(model, asked)
        if level is None:
            continue
        put(edits, t, keys, 'reasoning_effort' if asked is not None else next(k for k in keys if k != 'reasoning_effort_applied'), 'reasoning_effort_applied', level)
        if LEVELS[model].get('always'):
            edits += [(k['reasoning'][1], k['reasoning'][2], 'true') for w, o, k in out
                      if w[:len(where) - 1] == where[:-1] and o.get('reasoning') is False]
    return rewrite(path, t, edits)


def stamp_card(folder, rows):
    path = os.path.join(folder, 'card.md')
    if not rows or not os.path.exists(path):
        return False
    t = old = load(path)
    t = re.sub(re.escape(OPEN) + r'.*?' + re.escape(CLOSE) + r'\n\n', '', t, flags=re.S)
    groups = {}
    for role, configuration, asked, level in rows:
        groups.setdefault((asked, level), []).append(role if configuration == 'adapted' else f'{role} ({configuration})')
    level = LEVELS[slug(os.path.basename(folder))]
    lines = [OPEN, '## Thinking level', '', f"What LM Studio ran, which is not always what was asked: {level['why']}. The settings further down are as they were sent.", '',
             '| Roles | Asked for | Ran at |', '|---|---|---|']
    lines += [f"| {', '.join(names)} | {'nothing' if asked is None else asked} | {ran or 'not recorded'} |" for (asked, ran), names in sorted(groups.items(), key=str)]
    lines += ['', '**No conclusion can be drawn from a thinking level:** no test compared one level with another. '
              + ('It thought in every role, so none of its scores is a score without thinking.' if level.get('always')
                 else 'Chat compares thinking with not thinking, and nothing finer.'), CLOSE, '', '']
    spot = t.find('## Speed')
    spot = spot if spot >= 0 else len(t)
    t = t[:spot] + '\n'.join(lines) + t[spot:]
    if t != old:
        save(path, t)
    return t != old


def stamp_results():
    problems, changed = [], 0
    for folder in sorted(glob.glob(os.path.join(ROOT, 'models', '*', ''))):
        rows = []
        for path in sorted(glob.glob(folder + 'measurements/*.json') + glob.glob(folder + 'durability/*.json') + glob.glob(folder + 'card.json')):
            edited, found = stamp_model_file(path, problems)
            changed += edited
            rows += found
        changed += stamp_card(folder.rstrip('/\\'), rows)
    for path in sorted(glob.glob(os.path.join(ROOT, 'results', 'eee', 'data', '**', '*.json'), recursive=True)):
        changed += stamp_report(path, problems)
    print(f'results: {changed} files changed')
    return sorted(set(problems))


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, '/')


def load(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def save(path, text):
    with open(path + '.tmp', 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    os.replace(path + '.tmp', path)


def main(args):
    if not args:
        print(__doc__)
        return 2
    runs = args if args != ['--all'] else sorted((os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, 'runs', '*', 'ledger.json'))),
                                                 key=lambda r: [int(x) for x in r.split('-')])
    events = []
    for path in glob.glob(LOGS):
        with open(path, encoding='utf-8', errors='replace') as f:
            text = f.read()
        events += parse(text)
    stamps = [re.search(r'^\[?(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)', open(p, encoding='utf-8', errors='replace').read(4000), re.M) for p in glob.glob(LOGS)]
    first = min((dt.datetime.fromisoformat(m[1]) for m in stamps if m), default=None)
    problems = [p for run in runs for p in check_log(run, sorted(events), first)] + stamp_results()
    for p in problems:
        print('PROBLEM', p)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
