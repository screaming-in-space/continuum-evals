"""python -I checks/test_lmstudio.py"""
import importlib.util, json, os, unittest

spec = importlib.util.spec_from_file_location('lmstudio', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lmstudio.py'))
lm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lm)

HIGH = "[qwen3.8-27b] Reasoning setting 'high' is not supported by model 'a/b.gguf'. Supported settings: 'on', 'off'. Falling back to reasoning setting 'on'."


class Checks(unittest.TestCase):
    def test_a_message_is_read_from_its_own_line_or_the_next(self):
        found = list(lm.parse(f'2027-01-01 09:02:50  [WARN]\n {HIGH}\n[2027-01-01 09:02:51][ERROR][x] Error: gone\n[2027-01-01 09:02:52][INFO] fine'))
        self.assertEqual([(level, text) for _, level, text in found], [('WARN', HIGH), ('ERROR', '[x] Error: gone')])

    def test_only_the_two_thinking_warnings_are_explained(self):
        self.assertEqual(lm.explain(HIGH), ('level not offered', 'high', 'on'))
        self.assertEqual(lm.explain("No valid custom reasoning fields found in model 'm'. Reasoning setting 'off' cannot be converted to any custom KVs."), ('setting dropped', 'off', None))
        self.assertIsNone(lm.explain('request (21735 tokens) exceeds the available context size'))

    def test_the_level_a_model_ran_at(self):
        self.assertEqual(lm.applied('qwen3.8-27b', 'high'), 'xhigh')
        self.assertEqual(lm.applied('qwen4-35b-a3b', 'none'), 'off')
        self.assertEqual(lm.applied('muse-glimmer-1.5-30b', 'none'), 'xhigh')
        self.assertIsNone(lm.applied('gemma-4-26b-a4b-it', None))

    def test_a_name_finds_its_model_and_not_a_shorter_one(self):
        self.assertEqual(lm.slug('NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16'), 'nemotron-3.5-bolt-74b-a9b')
        self.assertEqual(lm.slug('ukisai/Swift-Qwen4-35B-A3B'), 'swift-qwen4-35b-a3b')
        self.assertIsNone(lm.slug('some-new-model'))

    def test_a_field_is_added_once_and_the_rest_is_kept_byte_for_byte(self):
        text = '{\n  "a": "it\\u0027s",\n  "sampling": { "x": 1.50 }\n}'
        for _ in range(2):
            out, edits = [], []
            lm.scan(text, 0, (), out)
            lm.put(edits, text, out[0][2], 'sampling', 'thinkingApplied', 'xhigh')
            for start, end, new in edits:
                text = text[:start] + new + text[end:]
        self.assertEqual(text, '{\n  "a": "it\\u0027s",\n  "thinkingApplied": "xhigh",\n  "sampling": { "x": 1.50 }\n}')
        json.loads(text)


if __name__ == '__main__':
    unittest.main()
