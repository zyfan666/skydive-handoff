"""Run with Chrome installed: uv run --with playwright python tests/test_page.py"""

import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

PAGE = (Path(__file__).resolve().parents[1] / "handoff.html").as_uri()


class HandoffPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        runner = sync_playwright().start()
        cls.addClassCleanup(runner.stop)
        cls.browser = runner.chromium.launch(channel="chrome", headless=True)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        self.page = self.browser.new_page(offline=True)
        self.addCleanup(self.page.close)
        self.find = self.page.locator
        self.errors, self.external = [], []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.on("request", self.record_request)
        self.page.goto(PAGE)
        expect(self.find("#practice")).to_be_visible()

    def tearDown(self):
        self.assertEqual(self.errors, [])
        self.assertEqual(self.external, [])

    def record_request(self, request):
        if request.url.startswith(("http:", "https:")):
            self.external.append(request.url)

    def test_review_resume_finish_and_reset(self):
        expect(self.find("#title")).to_have_value("未命名")
        self.find("#title").fill("云上见")
        self.find("#sample").click()
        first = self.find("#draft").input_value()
        self.assertIn("7316 R1", first)
        expect(self.find("#card")).to_contain_text("7316 R1")
        self.find("#next").click()
        expect(self.find("#card")).to_contain_text("7316 R2")
        expect(self.find("#title")).to_have_value("云上见")
        expect(self.find("#draft")).to_have_value("")
        self.find("[data-color='靛蓝']").click()
        self.find("#draft").fill(first)
        self.try_next()
        expect(self.find("#finish")).to_be_hidden()
        self.find("#draft").fill("")
        self.find("#sample").click()
        self.assertIn("7316 R2", self.find("#draft").input_value())
        self.find("#next").click()
        expect(self.find("#finish")).to_be_visible()
        self.find("#reset").click()
        expect(self.find("#card")).to_contain_text("7316 R1")
        expect(self.find("#title")).to_have_value("未命名")
        expect(self.find("#draft")).to_have_value("")

    def try_next(self):
        if self.find("#next").is_enabled():
            self.find("#next").click()

    def test_block_inconsistent_state_and_wrong_reports(self):
        report = "接力回报 7316 R1｜受阻｜已改标题｜暖橙｜没有海蓝"
        self.find("#draft").fill(report)
        self.try_next()
        expect(self.find("#card")).to_contain_text("7316 R1")
        self.find("#title").fill("云上见")
        self.find("#sample").click()
        expect(self.find("#draft")).to_have_value(report)
        for text in ("", report.replace("7316", "1234"), report.replace("R1", "R10")):
            self.find("#draft").fill(text)
            self.try_next()
            expect(self.find("#card")).to_contain_text("7316 R1")
        self.find("[data-color='松绿']").click()
        self.find("#draft").fill(report)
        self.try_next()
        expect(self.find("#card")).to_contain_text("7316 R1")

    def test_treat_title_as_text(self):
        self.find("#title").fill("<i>x</i>")
        expect(self.find("#posterTitle")).to_have_text("<i>x</i>")
        expect(self.find("#posterTitle i")).to_have_count(0)

    def test_narrow_view_and_report_builder(self):
        self.page.set_viewport_size({"width": 360, "height": 780})
        self.assert_no_overflow()
        self.find("#toolsTab").click()
        expect(self.find("#tools")).to_be_visible()
        copy = self.find("#copyReport")
        expect(copy).to_be_disabled()
        for field, value in {"number": "2947", "round": "3", "progress": "已选中",
                             "state": "编辑器", "detail": "无配色入口"}.items():
            self.find("#" + field).fill(value)
        expect(copy).to_be_enabled()
        report = self.find("#report").input_value()
        for value in ("2947 R3", "已选中", "编辑器", "无配色入口"):
            self.assertIn(value, report)
        self.assert_no_overflow()
        self.find("#number").fill("123")
        expect(copy).to_be_disabled()
        self.find("#number").fill("1234")
        self.find("#round").fill("0")
        expect(copy).to_be_disabled()

    def test_prompt_and_clipboard_fallback(self):
        # Use a fake clipboard so the tests never change the system clipboard.
        self.page.add_init_script("""
            Object.defineProperty(navigator, 'clipboard', { value: {
                writeText: async text => { window.copied = text; }
            } });
        """)
        self.page.reload()
        self.find("#copyCue").click()
        self.assertIn("7316 R1", self.page.evaluate("window.copied"))
        self.find("#toolsTab").click()
        request = self.find("#copyReturn")
        expect(request).to_be_disabled()
        self.find("#number").fill("0517")
        self.find("#round").fill("2")
        request.click()
        self.assertIn("0517 R2", self.page.evaluate("window.copied"))
        self.find("#progress").fill("保留这条草稿")
        expect(request).to_be_disabled()
        for key in ("planner", "skydive"):
            prompt = Path(__file__).resolve().parents[1] / "prompts" / (key + ".txt")
            self.find(f'[data-copy="{key}"]').click()
            self.assertEqual(self.page.evaluate("window.copied"), prompt.read_text().strip())
        self.page.evaluate("() => { navigator.clipboard.writeText = async () => { throw Error() } }")
        self.find('[data-copy="planner"]').click()
        expect(self.find("#planner")).to_be_focused()
        self.assertTrue(self.find("#planner").evaluate(
            "field => field.selectionStart === 0 && field.selectionEnd === field.value.length"))

    def test_multiline_observation(self):
        self.find("#title").fill("云上见")
        self.find("#draft").fill("接力回报 7316 R1\n已改标题。海蓝不可用。")
        self.find("#next").click()
        expect(self.find("#card")).to_contain_text("7316 R2")

    def assert_no_overflow(self):
        self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"), 360)


if __name__ == "__main__":
    unittest.main()
