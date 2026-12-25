import unittest
from pathlib import Path

from src.chains import load_prompt


class PromptLoadingTests(unittest.TestCase):
    def test_load_prompt_resolves_project_relative_paths(self):
        prompt = load_prompt("prompts/classification_prompt.txt")

        self.assertIn("customer_name", prompt)
        self.assertIn("ticket", prompt)

    def test_load_prompt_raises_a_clear_error_for_missing_file(self):
        missing_path = Path("prompts/not-a-real-prompt.txt")

        with self.assertRaisesRegex(
            FileNotFoundError,
            "Prompt file not found",
        ):
            load_prompt(missing_path)


if __name__ == "__main__":
    unittest.main()
