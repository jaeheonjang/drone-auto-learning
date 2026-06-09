import ast
import unittest
from pathlib import Path


SOURCE = Path(__file__).with_name("drone.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)


class DroneScriptStructureTest(unittest.TestCase):
    def test_script_is_valid_python_with_configurable_lecture_index(self):
        assignments = {
            node.targets[0].id: node.value
            for node in TREE.body
            if isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        }

        self.assertIn("LECTURE_INDEX", assignments)
        lecture_index = ast.literal_eval(assignments["LECTURE_INDEX"])
        self.assertIsInstance(lecture_index, int)
        self.assertGreaterEqual(lecture_index, 1)

    def test_script_defines_login_navigation_and_learning_loop(self):
        functions = {
            node.name
            for node in TREE.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        }

        self.assertIn("login", functions)
        self.assertIn("open_lecture", functions)
        self.assertIn("keep_learning_until_stopped", functions)

    def test_learning_loop_handles_optional_play_and_confirm_buttons(self):
        self.assertIn("get_by_role(\"button\", name=\"Play Video\")", SOURCE)
        self.assertIn("get_by_role(\"button\", name=\"확인\")", SOURCE)
        self.assertIn("KEEP_ALIVE_INTERVAL_SECONDS", SOURCE)

    def test_login_moves_on_after_exact_main_url_redirect(self):
        self.assertIn("MAIN_URL", SOURCE)
        self.assertIn("page.wait_for_url(MAIN_URL", SOURCE)
        self.assertIn("page.goto(LEARN_URL)", SOURCE)

    def test_login_fills_captcha_from_cli_and_clicks_login_link(self):
        self.assertIn("보안문자를 입력해주세요: ", SOURCE)
        self.assertIn("get_by_role(\"textbox\", name=\"보안문자를 입력해주세요\")", SOURCE)
        self.assertIn("get_by_label(\"로그인\").get_by_role(\"link\", name=\"로그인\")", SOURCE)

    def test_python_playwright_uses_first_property(self):
        self.assertNotIn(".first()", SOURCE)
        self.assertIn("locator(\"span\").first", SOURCE)

    def test_credentials_are_loaded_from_env_file_without_hardcoded_defaults(self):
        self.assertIn("load_settings()", SOURCE)
        self.assertIn("Path(__file__).with_name(\".env\")", SOURCE)
        self.assertNotIn("jaehun0630", SOURCE)
        self.assertNotIn("wkdwogjs", SOURCE)


if __name__ == "__main__":
    unittest.main()
