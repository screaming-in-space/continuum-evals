"""The public tests, run as their authors score them: IFEval (541 prompts) and GPQA Diamond (198 questions).

.tools/standard/venv/Scripts/python -I standard/standard.py <command>
  fetch                         the questions and IFEval's own checker, checked against pins.json, into .tools/standard/
  selftest                      scores answers whose result is known. Loads no model
  run <model> <run> [--tests ifeval,gpqa-diamond] [--thinking 32768] [--limit N]
                                loads the model alone, asks, scores. Takes the gpu lease and gives it back. Run again after a stop, it asks
                                only what has no answer yet; a damaged line counts as no answer
  score <model> <run> [--tests ...]
  table                         results/standard.md, from every model's scores

The engine's `model-quality answer` asks the questions, so settings and timings are recorded as in every other test. Each model is asked
with the samplers its chat test used, thinking on, as makers report these tests. GPQA's authors ask that its questions aren't
republished: the questions and the answers to them stay out of git, and only which were right is kept.
"""
import argparse, csv, glob, hashlib, importlib, json, math, os, random, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.join(ROOT, '.tools', 'standard')
PINS = os.path.join(ROOT, 'standard', 'pins.json')
CONTINUUM = os.path.join(ROOT, '.tools', 'continuum', 'continuum.exe')
INSTRUMENTS = os.path.join(ROOT, '..', 'continuum-engine', 'context', 'models', 'suites', 'instruments-1.json')
GOOGLE = 'https://raw.githubusercontent.com/google-research/google-research/e6890f85757dd84e27ca6df2dd30651dafad28e0/instruction_following_eval/'
GPQA = 'https://openaipublic.blob.core.windows.net/simple-evals/gpqa_diamond.csv'
FILES = {'ifeval.jsonl': GOOGLE + 'data/input_data.jsonl', 'gpqa_diamond.csv': GPQA,
         **{f'instruction_following_eval/{n}.py': f'{GOOGLE}{n}.py' for n in ('instructions', 'instructions_registry', 'instructions_util', 'evaluation_lib')}}
TESTS = {'ifeval': 541, 'gpqa-diamond': 198}
ANSWER_TOKENS = 8192

# OpenAI's simple-evals, 652c89d: the prompt and the pattern most published GPQA scores use.
GPQA_PROMPT = """
Answer the following multiple choice question. The last line of your response should be of the following format: 'Answer: $LETTER' (without quotes) where LETTER is one of ABCD. Think step by step before answering.

{Question}

A) {A}
B) {B}
C) {C}
D) {D}
""".strip()
GPQA_ANSWER = r'(?i)Answer[ \t]*:[ \t]*\$?([A-D])\$?'


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    os.replace(path + '.tmp', path)


# --- The questions -----------------------------------------------------------------------------------------------------

def fetch():
    pins = json.loads(read(PINS)) if os.path.exists(PINS) else {}
    new = {}
    for name, url in FILES.items():
        data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'python'}), timeout=60).read()
        new[name] = hashlib.sha256(data).hexdigest()
        if name in pins and pins[name] != new[name]:
            sys.exit(f'{name} changed since it was pinned. Scores on it would not compare: nothing was written.')
        path = os.path.join(HOME, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as f:
            f.write(data)
    if not pins:
        write(PINS, json.dumps(new, indent=2) + '\n')
    import nltk
    for package in ('punkt', 'punkt_tab'):
        nltk.download(package, download_dir=os.path.join(HOME, 'nltk_data'), quiet=True)
    for test in TESTS:
        write(battery(test), json.dumps({'name': test, 'version': '1', 'questions': questions(test)}, indent=1, ensure_ascii=False))
    print('; '.join(f'{t}: {len(questions(t))} questions' for t in TESTS))


def battery(test):
    return os.path.join(HOME, 'batteries', f'{test}-v1.json')


def questions(test):
    if test == 'ifeval':
        return [{'id': f'ifeval-{r["key"]}', 'category': 'InstructionFollowing', 'source': 'ifeval', 'prompt': r['prompt'],
                 'reference': "Scored by IFEval's own checker."} for r in ifeval_rows()]
    return [{'id': f'gpqa-{i:03}', 'category': 'Reasoning', 'source': 'gpqa-diamond', 'prompt': GPQA_PROMPT.format(Question=q, **dict(zip('ABCD', choices))),
             'reference': right} for i, (q, choices, right) in enumerate(gpqa_rows())]


def ifeval_rows():
    return [json.loads(line) for line in read(os.path.join(HOME, 'ifeval.jsonl')).splitlines() if line.strip()]


def gpqa_rows():
    """The order of each question's choices comes from simple-evals' seed, as one pass over the set."""
    with open(os.path.join(HOME, 'gpqa_diamond.csv'), encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    rng = random.Random(0)
    for r in rows:
        order = rng.sample(range(4), 4)
        given = [r['Correct Answer'], r['Incorrect Answer 1'], r['Incorrect Answer 2'], r['Incorrect Answer 3']]
        yield r['Question'], [given[i] for i in order], 'ABCD'[order.index(0)]


# --- The scores --------------------------------------------------------------------------------------------------------

def checker():
    os.environ['NLTK_DATA'] = os.path.join(HOME, 'nltk_data')
    sys.path.insert(0, HOME)
    import langdetect, nltk
    nltk.data.path.insert(0, os.environ['NLTK_DATA'])
    langdetect.DetectorFactory.seed = 0
    return importlib.import_module('instruction_following_eval.evaluation_lib')


def score_ifeval(answers):
    lib, out = checker(), {}
    for r in ifeval_rows():
        key = f'ifeval-{r["key"]}'
        if key in answers:
            given = lib.InputExample(key=r['key'], instruction_id_list=r['instruction_id_list'], prompt=r['prompt'], kwargs=r['kwargs'])
            strict, loose = (f(given, {r['prompt']: answers[key]}) for f in (lib.test_instruction_following_strict, lib.test_instruction_following_loose))
            out[key] = {'right': strict.follow_all_instructions, 'loose': loose.follow_all_instructions, 'instructions': strict.follow_instruction_list}
    return out


def score_gpqa(answers):
    out = {}
    for i, (_, _, right) in enumerate(gpqa_rows()):
        key = f'gpqa-{i:03}'
        if key in answers:
            m = re.search(GPQA_ANSWER, answers[key])
            out[key] = {'right': bool(m) and m[1].upper() == right, 'answered': bool(m)}
    return out


def interval(right, n):
    """Wilson's 95% interval, in percent."""
    if not n:
        return [0.0, 100.0]
    z, p = 1.959964, right / n
    middle, half = (p + z * z / (2 * n)) / (1 + z * z / n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [round(100 * (middle - half), 1), round(100 * (middle + half), 1)]


def tail(values, share):
    values = sorted(v for v in values if v is not None)
    return round(values[math.ceil(share * len(values)) - 1], 1) if values and (share < 0.99 or len(values) >= 200) else None


def folder(test, model, run):
    return os.path.join(ROOT, 'artifacts', test, model, run, 'thinking')


def score(model, run, test, asked=None):
    with open(os.path.join(folder(test, model, run), 'answers.jsonl'), encoding='utf-8') as f:
        rows = {r['questionId']: r['result'] for r in map(json.loads, f)}
    asked = asked or TESTS[test]
    # A call that failed is lost, never wrong: the model didn't answer it. An answer cut off by its cap is the model's own.
    got = {k: r for k, r in rows.items() if not r.get('error')}
    marks = (score_ifeval if test == 'ifeval' else score_gpqa)({k: r.get('content') or '' for k, r in got.items()})
    right, n = sum(m['right'] for m in marks.values()), len(marks)
    body = json.loads(next(iter(rows.values()))['requestBody'])
    settings = {k: v for k, v in body.items() if k not in ('messages', 'model', 'stream', 'stream_options')}
    room = settings.get('thinking_budget_tokens')
    times = {k: [(r.get('timing') or {}).get(k) for r in got.values()] for k in ('firstTokenMs', 'thinkingMs', 'lastTokenMs')}
    out = {'test': test, 'model': model, 'run': run, 'score': round(100 * right / n, 1) if n else None, 'interval95': interval(right, n),
           'right': right, 'scored': n, 'asked': asked, 'lost': asked - n, 'complete': n == TESTS[test],
           'answeredBy': sorted({r.get('responseModel') or '?' for r in got.values()}),
           'thinkingCutOff': sum((r.get('reasoningTokens') or 0) >= 0.98 * room for r in got.values()) if room else None,
           'answerCutOff': sum(r.get('finishReason') == 'length' for r in got.values()),
           'settings': settings, 'scoredBy': {'ifeval': "google-research e6890f8, IFEval's own checker: every instruction followed, strict",
                                             'gpqa-diamond': 'simple-evals 652c89d: its prompt, its order of choices and its answer pattern, asked once'}[test],
           'timesMs': {k: {'p95': tail(v, 0.95), 'p99': tail(v, 0.99), 'answers': sum(x is not None for x in v)} for k, v in times.items()},
           'questions': {k: m['right'] for k, m in sorted(marks.items())}}
    if test == 'ifeval':
        each = [x for m in marks.values() for x in m['instructions']]
        out |= {'looseScore': round(100 * sum(m['loose'] for m in marks.values()) / n, 1) if n else None,
                'instructionScore': round(100 * sum(each) / len(each), 1) if each else None}
    else:
        out['noAnswerFound'] = sum(not m['answered'] for m in marks.values())
    name = test if asked == TESTS[test] else f'{test}.first{asked}'
    write(os.path.join(ROOT, 'models', model, 'standard', f'{name}.json'), json.dumps(out, indent=2) + '\n')
    print(f'{model} {name}: {out["score"]} ({out["interval95"][0]} to {out["interval95"][1]}), {right} of {n}, {out["lost"]} lost, '
          f'{out["thinkingCutOff"]} cut off while thinking, {out["answerCutOff"]} while answering')
    return out


def table():
    found = {}
    for path in glob.glob(os.path.join(ROOT, 'models', '*', 'standard', '*.json')):
        s = json.loads(read(path))
        if s['asked'] == TESTS[s['test']]:
            found.setdefault(s['model'], {})[s['test']] = s
    cell = lambda s: '-' if not s else f"{s['score']} ({s['interval95'][0]} to {s['interval95'][1]})" + ('' if s['complete'] else f", {s['lost']} lost")
    lines = ['# Standard tests', '', 'Public tests, scored by their authors\' rules, each model with its maker\'s samplers and thinking on. Built by `standard/standard.py table`.',
             '', '| Model | IFEval, 541 prompts | GPQA Diamond, 198 questions | Cut off while thinking |', '|---|---|---|---|']
    for model in sorted(found, key=lambda m: -max(s['score'] or 0 for s in found[m].values())):
        s = found[model]
        lines.append(f"| {model} | {cell(s.get('ifeval'))} | {cell(s.get('gpqa-diamond'))} | {' and '.join(str(x['thinkingCutOff']) for x in s.values())} |")
    lines += ['', 'A score is the percentage right, with its 95% interval. IFEval counts a prompt only when every instruction in it was followed. GPQA is asked once, '
              'so a maker\'s average of several passes may differ. These questions are public, and a model may have been trained on them.', '']
    write(os.path.join(ROOT, 'results', 'standard.md'), '\n'.join(lines))
    print(f'results/standard.md: {len(found)} models')


# --- A run -------------------------------------------------------------------------------------------------------------

def call(*args, check=True):
    print('>', ' '.join(args), flush=True)
    done = subprocess.run([CONTINUUM, *args, '--headless'], cwd=ROOT)
    if check and done.returncode:
        raise RuntimeError(f'{args[0]} {args[1]} exited {done.returncode}')
    return done.returncode


def configuration(model, thinking):
    """What the chat test sent this model, with the room these tests need."""
    for name in ('chat.thinking', 'chat.adapted'):
        path = os.path.join(ROOT, 'models', model, 'measurements', f'{name}.json')
        if os.path.exists(path):
            s = json.loads(read(path))['settings']
            break
    else:
        raise RuntimeError(f'{model} has no chat measurement, and its settings come from that: run model-eval first')
    sampling = {k: v for k, v in s['sampling'].items() if k not in ('max_completion_tokens', 'max_output_tokens', 'thinking_budget_tokens', 'seed')}
    sampling |= {'max_output_tokens': thinking + ANSWER_TOKENS, 'thinking_budget_tokens': thinking, 'seed': 42}
    load = next((x for x in json.loads(read(INSTRUMENTS))['loads'] if x['model'] == model), {})
    return s['requestedId'], sampling, load


def saved(path):
    """The answers a file holds, by question. A failed call is asked again, and so is a line a sudden stop left unreadable."""
    rows, damaged = {}, 0
    if os.path.exists(path):
        with open(path, 'rb') as f:
            for line in filter(bytes.strip, f):
                try:
                    row = json.loads(line)
                    if not row['result'].get('error'):
                        rows.setdefault(row['questionId'], row)
                except (ValueError, KeyError, TypeError, AttributeError):
                    damaged += 1
    if damaged:
        print(f'{damaged} unreadable line(s) in {os.path.relpath(path, ROOT)}: those questions are asked again')
    return rows


def keep(path, rows):
    """Writes the answers whole or not at all, and waits until they are on the disk."""
    with open(path + '.new', 'w', encoding='utf-8', newline='\n') as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in rows.values())
        f.flush()
        os.fsync(f.fileno())
    os.replace(path + '.new', path)


def same_settings(rows, sampling=None, room=None):
    """Refuses to join answers made under different settings: a score is of one configuration."""
    seen = {json.dumps({k: v for k, v in json.loads(r['result']['requestBody']).items() if k != 'messages'}, sort_keys=True) for r in rows.values()}
    if len(seen) > 1:
        raise RuntimeError('the saved answers and the new ones were made under different settings')
    body = json.loads(next(iter(seen), '{}'))
    now = {**(sampling or {}), **({'max_completion_tokens': room} if room else {})}
    changed = [k for k, v in now.items() if k in body and float(body[k]) != float(v)]
    if changed:
        raise RuntimeError(f'the saved answers were made with another {", ".join(changed)}: move them away to start over')


def resume(place):
    """Gathers what earlier tries answered into earlier.jsonl, which leaves answers.jsonl to the questions still to ask."""
    answers, earlier = os.path.join(place, 'answers.jsonl'), os.path.join(place, 'earlier.jsonl')
    rows = {**saved(answers), **saved(earlier)}
    if rows:
        keep(earlier, rows)
    if os.path.exists(answers):
        os.remove(answers)
    return rows


def join(place):
    """Puts the earlier answers and the new ones back in one file."""
    answers, earlier = os.path.join(place, 'answers.jsonl'), os.path.join(place, 'earlier.jsonl')
    if os.path.exists(earlier):
        rows = {**saved(earlier), **saved(answers)}
        same_settings(rows)
        keep(answers, rows)
        os.remove(earlier)


def run(model, run_id, tests, thinking, limit):
    wanted, sampling, load = configuration(model, thinking)
    room = thinking + ANSWER_TOKENS
    whole, left = {}, {}
    for test in tests:
        place, b = folder(test, model, run_id), json.loads(read(battery(test)))
        if limit:
            b |= {'name': f'{test}-first{limit}', 'questions': b['questions'][:limit]}
        same_settings({**saved(os.path.join(place, 'answers.jsonl')), **saved(os.path.join(place, 'earlier.jsonl'))}, sampling, room)
        whole[test] = b
        done = resume(place)
        left[test] = b | {'questions': [q for q in b['questions'] if q['id'] not in done]}
        print(f'{test}: {len(b["questions"]) - len(left[test]["questions"])} answered before, {len(left[test]["questions"])} to ask')
    if not any(b['questions'] for b in left.values()):
        for test in tests:
            join(folder(test, model, run_id))
            score(model, run_id, test, limit)
        return table()
    if call('lease', 'take', 'gpu', '--purpose', f'standard tests {run_id}, {model}', '--minutes', '600', check=False):
        sys.exit('The card is held: nothing was loaded.')
    try:
        sets = [a for k, v in (load.get('set') or {}).items() for a in ('--set', f'{k}={v}')]
        # A battery gives an answer at most half the context.
        call('models', 'up', '--model', wanted, '--context', str(2 * room), *sets)
        # The first after a swap can be slow while the card lets go of the last model, so it has three tries.
        floor = ['--floor', str(load['floor'])] if load.get('floor') else []
        if all(call('models', 'warmup', *floor, check=False) for _ in range(3)):
            raise RuntimeError(f'{model} stayed under its minimum speed')
        for test in tests:
            b = left[test]
            if not b['questions']:
                join(folder(test, model, run_id))
                score(model, run_id, test, limit)
                continue
            # The tool looks a question file up by name in its own folder, again once the answers are in.
            write(os.path.join(os.path.dirname(CONTINUUM), 'Quality', 'Batteries', f'{b["name"]}-v1.json'), json.dumps(b, ensure_ascii=False))
            call('model-quality', 'answer', '--battery', f'{b["name"]}-v1', '--instances', wanted, '--role', 'chat',
                 '--sampling', ','.join(f'{k}={v}' for k, v in sampling.items()), '--seeds', '42', '--max-output', str(room),
                 '--run', os.path.relpath(folder(test, model, run_id), ROOT), '--report-to', os.path.join(HOME, 'eee'))
            write(os.path.join(os.path.dirname(CONTINUUM), 'Quality', 'Batteries', f'{b["name"]}-v1.json'), json.dumps(whole[test], ensure_ascii=False))
            join(folder(test, model, run_id))
            score(model, run_id, test, limit)
    finally:
        call('lease', 'release', 'gpu', check=False)
    table()


def selftest():
    rows = list(gpqa_rows())
    assert len(rows) == 198 and len(ifeval_rows()) == 541, 'wrong number of questions'
    assert len({q['id'] for t in TESTS for q in questions(t)}) == 739, 'an id repeats'
    letters = [right for _, _, right in rows]
    assert all(40 <= letters.count(x) <= 60 for x in 'ABCD'), 'the right answers are not spread over the letters'
    ids = [f'gpqa-{i:03}' for i in range(198)]
    good = score_gpqa({k: f'Because.\n\nAnswer: {x}' for k, x in zip(ids, letters)})
    bad = score_gpqa({k: f'Answer: {"ABCD"[("ABCD".index(x) + 1) % 4]}' for k, x in zip(ids, letters)})
    none = score_gpqa({k: 'I am not sure.' for k in ids})
    assert sum(m['right'] for m in good.values()) == 198 and not any(m['right'] for m in bad.values()), 'GPQA marks are wrong'
    assert not any(m['right'] or m['answered'] for m in none.values()), 'GPQA found an answer where there is none'
    by = {}
    for r in ifeval_rows():
        if len(r['instruction_id_list']) == 1:
            by.setdefault(r['instruction_id_list'][0], r)
    cases = [('punctuation:no_comma', 'No marks of that kind here.', 'Well, here is one.'), ('change_case:english_lowercase', 'all of this is small.', 'This Is Not.'),
             ('startend:quotation', '"Wrapped."', 'Not wrapped.'), ('detectable_format:json_format', '{"a": 1}', 'a is 1')]
    for kind, follows, breaks in cases:
        key = f'ifeval-{by[kind]["key"]}'
        assert score_ifeval({key: follows})[key]['right'] is True and score_ifeval({key: breaks})[key]['right'] is False, f'{kind} is marked wrongly'
    marks = score_ifeval({f'ifeval-{r["key"]}': 'A short answer.' for r in ifeval_rows()})
    assert len(marks) == 541, 'a prompt could not be scored'
    low, high = interval(50, 100)
    assert (low, high) == (40.4, 59.6), 'the interval is wrong'
    print(f'passed: GPQA right 198 of 198, wrong 0 of 198; IFEval {len(cases)} instruction kinds both ways, and all 541 prompts score')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('command', choices=['fetch', 'selftest', 'run', 'score', 'table'])
    p.add_argument('model', nargs='?')
    p.add_argument('run', nargs='?')
    p.add_argument('--tests', default=','.join(TESTS))
    p.add_argument('--thinking', type=int, default=32768)
    p.add_argument('--limit', type=int)
    a = p.parse_args()
    picked = a.tests.split(',')
    if a.command in ('run', 'score') and not (a.model and a.run and all(t in TESTS for t in picked)):
        p.error('name the model and the run; the tests are ' + ', '.join(TESTS))
    if a.command == 'run':
        run(a.model, a.run, picked, a.thinking, a.limit)
    elif a.command == 'score':
        for t in picked:
            score(a.model, a.run, t, a.limit)
        table()
    else:
        {'fetch': fetch, 'selftest': selftest, 'table': table}[a.command]()
