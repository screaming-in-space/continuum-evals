"""python -I checks/test_guard.py. Nothing real is stopped: what stops things is replaced."""
import importlib.util, json, os, tempfile, unittest

spec = importlib.util.spec_from_file_location('guard', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guard.py'))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


class Guard(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        g.ROOT, g.QUEUE = self.dir.name, os.path.join(self.dir.name, 'log.txt')
        g.lm.LOGS = os.path.join(self.dir.name, 'lm', '*.log')
        os.mkdir(os.path.join(self.dir.name, 'lm'))
        self.stopped, self.out, self.turn = [], [], 0
        g.stop_everything, g.leave_out = self.stopped.append, lambda m, why: self.out.append(m)
        g.memory_left, g.stores_down, g.loaded = lambda: 20.0, list, lambda: ['one']
        g.print = lambda *a, **k: None

    def tearDown(self):
        self.dir.cleanup()

    def put(self, name, text, how='w'):
        path = os.path.join(self.dir.name, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, how, encoding='utf-8', newline='') as f:
            f.write(text)

    def run_with(self, model, *turns):
        """Starts a run of the model, then does one thing before each look, and ends the queue."""
        self.put('log.txt', f'10:00:00 {model}: 20270101-1 started\n')
        self.put('runs/20270101-1/plan.json', json.dumps({'items': [{'role': 'chat', 'configuration': 'thinking', 'sampling': {'thinking_budget_tokens': 100}}]}))
        self.ledger('running')
        self.put('lm/a.log', '')
        todo = [*turns, *[lambda: None] * 4, lambda: self.put('log.txt', '12:00:00 end: 1 runs\n', 'a')]

        def sleep(_):
            todo[self.turn]()
            self.turn += 1
        g.time.sleep = sleep
        return g.watch()

    def ledger(self, state, problem=None):
        self.put('runs/20270101-1/ledger.json', json.dumps({'steps': {'a.b': {'state': state}}, 'loads': [{'problem': problem}]}))

    def test_a_clean_queue_runs_to_its_end(self):
        self.assertEqual((self.run_with('known'), self.stopped), (0, []))

    def test_a_failed_step_stops_everything(self):
        self.assertEqual((self.run_with('known', lambda: self.ledger('failed')), self.stopped), (1, ['a.b failed']))

    def test_cut_off_answers_stop_it_once_there_are_ten(self):
        rows = lambda n, cut: '\n'.join('{"reasoningTokens": %d}' % (100 if i < cut else 5) for i in range(n))
        self.assertEqual(self.run_with('known', lambda: self.put('artifacts/chat/known/20270101-1/thinking/answers.jsonl', rows(9, 9))), 0)
        self.turn = 0
        self.assertEqual(self.run_with('known', lambda: self.put('artifacts/chat/known/20270101-1/thinking/answers.jsonl', rows(20, 2))), 1)
        self.assertIn('2 of 20', self.stopped[0])

    def test_an_unexplained_warning_stops_it_and_a_known_one_does_not(self):
        known = "2027-01-01 10:00:01  [WARN]\n [qwen3.8-27b] Reasoning setting 'high' is not supported by model 'x'. Falling back to reasoning setting 'on'.\nmore\nmore\n"
        self.assertEqual(self.run_with('known', lambda: self.put('lm/a.log', known, 'a')), 0)
        self.turn = 0
        self.assertEqual(self.run_with('known', lambda: self.put('lm/a.log', '2027-01-01 10:00:01  [ERROR]\n [known] Error: gone\nmore\nmore\n', 'a')), 1)

    def test_a_new_model_that_will_not_load_is_left_out(self):
        new = g.SKIPPABLE[0]
        self.assertEqual(self.run_with(new, lambda: self.ledger('failed', 'SLOW 40 tok/s, floor 100'), lambda: self.put('log.txt', f'10:05:00 {new}: run exit 1, grade exit 2\n', 'a')), 0)
        self.assertEqual(self.stopped, [])

    def test_a_new_model_that_loads_and_then_fails_still_stops_it(self):
        self.assertEqual(self.run_with(g.SKIPPABLE[0], lambda: self.ledger('failed')), 1)

    def test_short_memory_leaves_out_a_new_model_and_stops_for_a_known_one(self):
        g.memory_left = lambda: 1.0
        self.assertEqual((self.run_with(g.SKIPPABLE[1]), self.out), (0, [g.SKIPPABLE[1]]))
        self.turn = 0
        self.assertEqual(self.run_with('known'), 1)


if __name__ == '__main__':
    unittest.main()
