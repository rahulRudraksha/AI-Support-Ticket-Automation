import os
import unittest
from unittest.mock import patch

from src.llm import create_llm


class LlmConfigurationTests(unittest.TestCase):
    @patch("src.llm.load_dotenv")
    @patch("src.llm.ChatOpenAI")
    def test_create_llm_configures_groq_openai_compatibility(
        self,
        chat_open_ai,
        _load_dotenv,
    ):
        with patch.dict(
            os.environ,
            {
                "GROQ_API_KEY": "test-groq-key",
                "GROQ_OPENAI_MODEL": "openai/gpt-oss-120b",
            },
            clear=True,
        ):
            result = create_llm()

        self.assertIs(result, chat_open_ai.return_value)
        chat_open_ai.assert_called_once_with(
            model="openai/gpt-oss-120b",
            api_key="test-groq-key",
            base_url="https://api.groq.com/openai/v1",
            temperature=0,
        )

    @patch("src.llm.load_dotenv")
    def test_create_llm_exits_when_groq_key_is_missing(self, _load_dotenv):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(SystemExit):
                create_llm()


if __name__ == "__main__":
    unittest.main()
