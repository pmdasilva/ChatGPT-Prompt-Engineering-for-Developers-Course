import unittest
from unittest.mock import patch

from fastapi import FastAPI, HTTPException

import app as web
from chatbot import DEFAULT_PROMPT_PROFILE, PromptProfile


def make_profile(name: str = "Tutor") -> PromptProfile:
    return PromptProfile(
        name=name,
        description="Descrição",
        instructions="Instruções",
        model="DeepSeek",
        model_version="deepseek-flash",
        temperature=0.7,
        thinking_enabled=True,
        reference_count=0,
        max_tokens=1024,
        profile_id="profile-1",
    )


class FastAPIAppTests(unittest.TestCase):
    def test_exports_vercel_fastapi_entrypoint_and_serves_interface(self):
        self.assertIsInstance(web.app, FastAPI)
        self.assertIn("/", {route.path for route in web.app.routes})
        self.assertIn("Configuração do prompt", web.index())

    def test_prompt_endpoint_includes_default_and_shared_profiles(self):
        saved_profile = make_profile()
        with patch.object(web, "_get_profiles", return_value=[saved_profile]):
            profiles = web.list_prompts()

        self.assertEqual(
            [profile["name"] for profile in profiles],
            ["Padrão", "Tutor"],
        )

    def test_chat_converts_history_and_uses_selected_prompt(self):
        request = web.ChatInput(
            message="Pergunta atual",
            prompt_name="Padrão",
            history=[web.ChatTurn(role="user", content="Pergunta anterior")],
        )
        client = object()
        with (
            patch.object(web, "_get_profile", return_value=DEFAULT_PROMPT_PROFILE),
            patch.object(web, "_get_client", return_value=client),
            patch.object(web, "generate_answer", return_value="Resposta") as generate,
        ):
            result = web.chat(request)

        self.assertEqual(result, {"answer": "Resposta"})
        generate.assert_called_once_with(
            client,
            "Pergunta atual",
            [("Aluno", "Pergunta anterior")],
            DEFAULT_PROMPT_PROFILE,
        )

    def test_reserved_default_prompt_cannot_be_created(self):
        payload = web.PromptInput(
            name="Padrão",
            description="",
            instructions="Instruções",
            model_version="deepseek-flash",
            temperature=0.7,
            thinking_enabled=True,
            reference_count=0,
            max_tokens=1024,
        )
        with self.assertRaises(HTTPException) as raised:
            web.create_prompt(payload)

        self.assertEqual(raised.exception.status_code, 422)


if __name__ == "__main__":
    unittest.main()
