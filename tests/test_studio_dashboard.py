from html.parser import HTMLParser
from pathlib import Path
import unittest

HTML = Path(__file__).resolve().parents[1] / "studio" / "index.html"


class DashboardParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.views = set()
        self.has_viewport = False
        self.external_scripts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "button" and "data-view" in attrs:
            self.views.add(attrs["data-view"])
        if tag == "meta" and attrs.get("name") == "viewport":
            self.has_viewport = True
        if tag == "script" and attrs.get("src", "").startswith(("http://", "https://")):
            self.external_scripts.append(attrs["src"])


class StudioDashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = HTML.read_text(encoding="utf-8")
        cls.parser = DashboardParser()
        cls.parser.feed(cls.source)
        cls.parser.close()

    def test_html_parses_and_has_mobile_viewport(self):
        self.assertIn("<!doctype html>", self.source.lower())
        self.assertTrue(self.parser.has_viewport)

    def test_all_primary_views_have_sections_and_navigation(self):
        for view in ("overview", "tasks", "approvals", "team"):
            self.assertIn(view, self.parser.views)
            self.assertIn(f"view-{view}", self.parser.ids)

    def test_task_creation_and_filter_controls_exist(self):
        for element_id in ("newTask", "taskForm", "taskSearch", "taskFilter", "taskRows"):
            self.assertIn(element_id, self.parser.ids)

    def test_demo_and_safety_state_is_explicit(self):
        self.assertIn("Demo mode", self.source)
        self.assertIn("no live agents", self.source)
        self.assertIn("session", self.source.lower())
        self.assertIn("blocked", self.source.lower())

    def test_no_remote_script_dependencies(self):
        self.assertEqual([], self.parser.external_scripts)


if __name__ == "__main__":
    unittest.main()
