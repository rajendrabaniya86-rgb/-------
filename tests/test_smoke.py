import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")

class AppParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.tags = []
    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        for key, value in attrs:
            if key == "id":
                self.ids.append(value)

class AppSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = AppParser()
        cls.parser.feed(HTML)

    def test_required_app_sections_exist(self):
        for section in ("home", "answer", "quiz", "cards", "notes", "manage"):
            self.assertIn(f'id="{section}"', HTML)

    def test_required_features_exist(self):
        for feature in ("smartStudyData", "exportData", "importDataButton",
                        "startQuiz", "flipCard", "saveNote", "timerStart", "localAnswerSearch", "answerForm", "answerTokens"):
            self.assertIn(feature, HTML)

    def test_html_ids_are_unique(self):
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)),
                         "Duplicate HTML id attributes found")

    def test_pwa_assets_exist(self):
        for filename in ("manifest.webmanifest", "sw.js", "icon.svg"):
            self.assertTrue((ROOT / filename).is_file(), filename)

    def test_manifest_is_valid_json(self):
        import json
        json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
