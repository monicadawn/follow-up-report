import tempfile
import unittest
from datetime import date
from pathlib import Path
from followups import build_report

class FollowupTests(unittest.TestCase):
    def report(self, text, days=7):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'test.csv'
            path.write_text(text, encoding='utf-8')
            return build_report(path, date(2027, 1, 5), days)

    def test_sort_and_filter(self):
        r = self.report('task,due_date,status\nSoon,2027-01-10,Open\nOld,2027-01-01,Open\nDone,2027-01-02,Done\nLater,2027-02-01,Open\n')
        self.assertEqual([item['task'] for item in r['items']], ['Old', 'Soon'])
        self.assertEqual(r['items'][0]['days_until_due'], -4)

    def test_invalid_date_reported(self):
        r = self.report('task,due_date,status\nTask,wrong,Open\n')
        self.assertEqual(r['errors'][0]['line'], 2)

    def test_missing_columns_fails(self):
        with self.assertRaises(ValueError):
            self.report('task,status\nSample,Open\n')

    def test_days_cannot_be_negative(self):
        with self.assertRaises(ValueError):
            self.report('task,due_date,status\n', -1)

if __name__ == '__main__':
    unittest.main()
