import unittest, tempfile, csv
from unittest.mock import patch
from router import classify,run,Path
class Tests(unittest.TestCase):
    def test_examples(self):
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)
            for p in Path('samples').glob('*.eml'):
                (src/p.name).write_bytes(p.read_bytes())
            (src/'duplicate.eml').write_bytes((src/'1.eml').read_bytes())
            run(src,src/'out.csv')
            with (src/'out.csv').open() as f:
                self.assertEqual([r['queue'] for r in csv.DictReader(f)],['Billing','Support','Sales','Review'])
    def test_unknown(self):
        self.assertEqual(classify('Hello')[0],'Review')
    @patch('urllib.request.urlopen',side_effect=TimeoutError)
    def test_timeout(self,mock):
        self.assertEqual(classify('demo','test')[0],'Review')
    @patch('urllib.request.urlopen')
    def test_model(self,mock):
        import json
        for label in ('Sales','Other'):
            mock.return_value.__enter__.return_value.read.return_value=json.dumps({'response':json.dumps({'queue':label})})
            self.assertEqual(classify('demo','test')[0],label if label=='Sales' else 'Review')
