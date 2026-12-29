import unittest
from pathlib import Path
from check_profile import validate

page = (Path(__file__).resolve().parents[1]/'README.md').read_text('utf-8')

class ProfileTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual([], validate(page,b'GIF89a'))
    def test_wrong_gif(self):
        self.assertTrue(validate(page,b'broken'))
    def test_missing_image(self):
        self.assertTrue(validate(page.replace('river.gif','other.gif'),b'GIF87a'))
    def test_language_link(self):
        self.assertTrue(validate(page.replace('#فارسی','#unknown'),b'GIF89a'))
    def test_direction(self):
        self.assertTrue(validate(page.replace('dir="rtl"','dir="ltr"'),b'GIF89a'))
    def test_mismatch(self):
        self.assertTrue(validate(page.replace('Engineering-Macros-Kaveh','bad',1),b'GIF89a'))
    def test_extra_repository(self):
        self.assertTrue(validate(page.replace('</div>', '[extra](https://github.com/example/other)\n</div>'),b'GIF89a'))
    def test_duplicate(self):
        self.assertTrue(validate(page.replace('Academic-Tools-Farhang','Engineering-Software-Arash'),b'GIF89a'))

if __name__ == '__main__':
    unittest.main()
