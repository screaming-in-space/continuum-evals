"""Continuing IFEval and GPQA after a stop. Loads no model: the engine is a stand-in that answers what it's asked."""
import importlib.util, json, os, shutil, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('standard', os.path.join(HERE, '..', 'standard', 'standard.py'))
std = importlib.util.module_from_spec(spec)
spec.loader.exec_module(std)
SAMPLING = {'temperature': 1, 'max_output_tokens': 40960, 'thinking_budget_tokens': 32768}


def answer(key, temperature=1, error=None):
    body = {'temperature': temperature, 'max_completion_tokens': 40960, 'thinking_budget_tokens': 32768, 'messages': [{'content': key}]}
    return {'questionId': key, 'result': {'content': 'x', 'error': error, 'requestBody': json.dumps(body)}}


class Resume(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.asked, self.loads, self.scored, self.stop_after = [], 0, [], None
        std.ROOT, std.HOME, std.CONTINUUM = self.root, os.path.join(self.root, 'home'), os.path.join(self.root, 'tool', 'continuum.exe')
        self.questions = {'ifeval': [f'i{n}' for n in range(10)], 'gpqa-diamond': [f'g{n}' for n in range(4)]}
        self.batteries = os.path.join(self.root, 'tool', 'Quality', 'Batteries')
        for d in (std.HOME, self.batteries):
            os.makedirs(d)
        std.battery = lambda test: os.path.join(self.root, test + '.json')
        for test, ids in self.questions.items():
            with open(std.battery(test), 'w', encoding='utf-8') as f:
                json.dump({'name': test, 'questions': [{'id': i} for i in ids]}, f)
        std.configuration = lambda model, thinking: (model, SAMPLING, {})
        std.score = lambda model, run, test, asked=None: self.scored.append(test)
        std.table, std.call = lambda: None, self.call

    def tearDown(self):
        shutil.rmtree(self.root)

    def call(self, *args, check=True):
        self.loads += args[:2] == ('models', 'up')
        if args[:2] == ('model-quality', 'answer'):
            with open(os.path.join(self.batteries, args[args.index('--battery') + 1] + '.json'), encoding='utf-8') as f:
                ids = [q['id'] for q in json.load(f)['questions']]
            place = os.path.join(self.root, args[args.index('--run') + 1])
            os.makedirs(place, exist_ok=True)
            for n, i in enumerate(ids):
                if n == self.stop_after:
                    raise KeyboardInterrupt
                self.asked.append(i)
                with open(os.path.join(place, 'answers.jsonl'), 'a', encoding='utf-8') as f:
                    f.write(json.dumps(answer(i)) + '\n')
        return 0

    def path(self, test='ifeval', name='answers.jsonl'):
        return os.path.join(std.folder(test, 'm', 'r'), name)

    def put(self, rows, tail=b''):
        os.makedirs(os.path.dirname(self.path()), exist_ok=True)
        with open(self.path(), 'wb') as f:
            f.write(b''.join(json.dumps(r).encode() + b'\n' for r in rows) + tail)

    def go(self, tests=('ifeval', 'gpqa-diamond')):
        std.run('m', 'r', list(tests), 32768, None)

    def whole(self, test='ifeval'):
        with open(self.path(test), encoding='utf-8') as f:
            ids = [json.loads(line)['questionId'] for line in f]
        self.assertEqual(sorted(ids), sorted(self.questions[test]))
        self.assertFalse(os.path.exists(self.path(test, 'earlier.jsonl')))

    def test_a_first_run_asks_everything(self):
        self.go()
        self.assertEqual(self.asked, self.questions['ifeval'] + self.questions['gpqa-diamond'])
        self.whole(), self.whole('gpqa-diamond')

    def test_zeros_left_by_a_freeze_are_dropped_and_the_rest_asked(self):
        self.put([answer(f'i{n}') for n in range(6)], b'\0' * 900)
        self.go(['ifeval'])
        self.assertEqual(self.asked, ['i6', 'i7', 'i8', 'i9'])
        self.whole()

    def test_half_a_line_and_a_failed_call_are_asked_again(self):
        self.put([answer('i0'), answer('i1', error='timeout')], b'{"questionId":"i2","res')
        self.go(['ifeval'])
        self.assertEqual(self.asked, [f'i{n}' for n in range(1, 10)])
        self.whole()

    def test_two_stops_in_a_row_lose_nothing(self):
        for self.stop_after in (3, 4):
            with self.assertRaises(KeyboardInterrupt):
                self.go(['ifeval'])
        self.stop_after = None
        self.go(['ifeval'])
        self.assertEqual(self.asked, self.questions['ifeval'])
        self.whole()

    def test_a_finished_test_is_scored_without_loading_the_model(self):
        self.put([answer(i) for i in self.questions['ifeval']])
        self.go(['ifeval'])
        self.assertEqual((self.asked, self.loads, self.scored), ([], 0, ['ifeval']))
        self.whole()

    def test_other_settings_are_refused_and_nothing_is_touched(self):
        self.put([answer('i0', temperature=0.2)])
        with open(self.path(), 'rb') as f:
            before = f.read()
        with self.assertRaisesRegex(RuntimeError, 'temperature'):
            self.go(['ifeval'])
        with open(self.path(), 'rb') as f:
            self.assertEqual(f.read(), before)
        self.assertEqual(self.loads, 0)

    def test_the_tool_gets_its_whole_question_file_back(self):
        self.put([answer('i0')])
        self.go(['ifeval'])
        with open(os.path.join(self.batteries, 'ifeval-v1.json'), encoding='utf-8') as f:
            self.assertEqual(len(json.load(f)['questions']), 10)


if __name__ == '__main__':
    unittest.main()
