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

    def test_dashboard_uses_live_same_origin_api(self):
        for endpoint in ("/api/health", "/api/tasks", "/api/tasks/review", "/api/tasks/cancel", "/api/workers", "/api/workers/enroll", "/api/workers/revoke", "/api/audit"):
            self.assertIn(endpoint, self.source)
        self.assertIn("credentials:\"same-origin\"", self.source)
        self.assertIn("Live · private D1", self.source)
        self.assertNotIn("Demo mode", self.source)
        self.assertNotIn("let tasks=[{", self.source)
        self.assertIn("Founder gate", self.source)
        self.assertIn("not paired", self.source.lower())

    def test_task_template_picker_uses_live_catalog(self):
        self.assertIn('id="taskTemplate"', self.source)
        self.assertIn("/api/task-templates", self.source)
        self.assertIn('template_id:d.get("template_id")||null', self.source)


    def test_task_cancellation_is_available_for_active_tasks(self):
        self.assertIn('data-cancel=', self.source)
        self.assertIn('/api/tasks/cancel', self.source)
        self.assertIn('<option value="cancelled">Cancelled</option>', self.source)
        self.assertIn('["queued","in_progress","blocked"].includes(t.status)', self.source)

    def test_no_remote_script_dependencies(self):
        self.assertEqual([], self.parser.external_scripts)


if __name__ == "__main__":
    unittest.main()
