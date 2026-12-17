import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

import app as web
from chatbot import (
    DEFAULT_PROMPT_PROFILE,
    AnswerMetrics,
    AnswerResult,
    PromptProfile,
    estimate_cost_range,
    generate_answer_with_metrics,
)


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
    def test_default_prompt_sends_conditional_instructions_with_each_question(self):
        client = Mock()
        client.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="Resposta"))],
            usage=None,
        )
        for question in (
            "Como funciona uma rede neural?",
            "Explique passo a passo o treinamento.",
            "Compare Random Forest e XGBoost.",
            "O que é overfitting?",
        ):
            with self.subTest(question=question):
                generate_answer_with_metrics(client, question)
                messages = client.chat.completions.create.call_args.kwargs["messages"]
                self.assertEqual(messages[0]["role"], "system")
                for expression in ("como funciona", "passo a passo", "compare"):
                    self.assertIn(expression, messages[0]["content"])
                self.assertIn("responda diretamente", messages[0]["content"])
                self.assertIn("Formate tabelas em Markdown", messages[0]["content"])
                self.assertIn(question, messages[-1]["content"])

    def test_shared_history_endpoints(self):
        client = TestClient(web.app)
        payload = {"message": "Oi", "answer": "Olá", "prompt_name": "Padrão"}
        with patch.object(web.chat_storage, "list_conversations", return_value=[]) as listing:
            response = client.get("/api/conversations")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.headers["cache-control"], "no-store")
            listing.assert_called_once_with()
        with patch.object(web.chat_storage, "create_conversation", return_value={"_id": "new"}) as create:
            response = client.post("/api/conversations", json=payload)
            self.assertEqual(response.status_code, 201)
            create.assert_called_once_with("Oi", "Olá", "Padrão")
        with patch.object(web.chat_storage, "get_conversation", return_value=None) as get:
            self.assertEqual(client.get("/api/conversations/missing").status_code, 404)
            get.assert_called_once_with("missing")
        with patch.object(web.chat_storage, "append_exchange", return_value=True) as append:
            self.assertEqual(client.post("/api/conversations/new/exchanges", json=payload).status_code, 200)
            append.assert_called_once_with("new", "Oi", "Olá", "Padrão")
        with patch.object(web.chat_storage, "delete_conversation", return_value=True) as delete:
            self.assertEqual(client.delete("/api/conversations/new").status_code, 200)
            delete.assert_called_once_with("new")

    def test_estimated_cost_range_uses_cache_and_model_rates(self):
        usage = SimpleNamespace(
            prompt_tokens=1_000_000,
            prompt_cache_hit_tokens=250_000,
            prompt_cache_miss_tokens=750_000,
            completion_tokens=1_000_000,
        )
        self.assertEqual(
            estimate_cost_range("deepseek-flash", usage, "https://api.deepseek.com/"),
            (0.71325, 1.4265),
        )
        self.assertEqual(
            estimate_cost_range("deepseek-v4-pro", usage, "https://api.deepseek.com/"),
            (2.4805, 4.961),
        )

    def test_estimated_cost_is_unavailable_without_reliable_inputs(self):
        usage = SimpleNamespace(prompt_tokens=10, completion_tokens=5)
        self.assertIsNone(estimate_cost_range("deepseek-flash", usage, "https://api.deepseek.com/"))
        usage.prompt_cache_hit_tokens = 2
        usage.prompt_cache_miss_tokens = 7
        self.assertIsNone(estimate_cost_range("deepseek-flash", usage, "https://api.deepseek.com/"))
        usage.prompt_cache_miss_tokens = 8
        self.assertIsNone(estimate_cost_range("unknown", usage, "https://api.deepseek.com/"))
        self.assertIsNone(estimate_cost_range("deepseek-flash", usage, "https://example.com/"))

    def test_answer_metrics_include_cost_range(self):
        response = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="Resposta"))],
            usage=SimpleNamespace(
                prompt_tokens=10,
                completion_tokens=5,
                total_tokens=15,
                prompt_cache_hit_tokens=2,
                prompt_cache_miss_tokens=8,
            ),
        )
        client = Mock()
        client.base_url = "https://api.deepseek.com/"
        client.chat.completions.create.return_value = response
        result = generate_answer_with_metrics(client, "Teste")
        self.assertIsNotNone(result)
        self.assertEqual(result.metrics.estimated_cost_min_usd, 0.000004206)
        self.assertEqual(result.metrics.estimated_cost_max_usd, 0.000008412)

    def test_answer_metrics_use_api_usage_and_measure_response(self):
        response = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="Olá mundo"))],
            usage=SimpleNamespace(prompt_tokens=12, completion_tokens=5, total_tokens=17),
        )
        client = Mock()
        client.chat.completions.create.return_value = response
        with patch("chatbot.time.perf_counter", side_effect=[10.0, 11.25]):
            result = generate_answer_with_metrics(client, "Teste")

        self.assertIsNotNone(result)
        self.assertEqual(result.answer, "Olá mundo")
        self.assertEqual(result.metrics.response_time, 1.25)
        self.assertEqual(result.metrics.prompt_tokens, 12)
        self.assertEqual(result.metrics.completion_tokens, 5)
        self.assertEqual(result.metrics.total_tokens, 17)
        self.assertEqual(result.metrics.characters, 9)

    def test_answer_metrics_allow_missing_usage(self):
        response = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="Resposta"))],
            usage=None,
        )
        client = Mock()
        client.chat.completions.create.return_value = response
        result = generate_answer_with_metrics(client, "Teste")

        self.assertIsNotNone(result)
        self.assertIsNone(result.metrics.prompt_tokens)
        self.assertIsNone(result.metrics.completion_tokens)
        self.assertIsNone(result.metrics.total_tokens)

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

    def test_study_draft_extracts_fields_without_writing_a_record(self):
        client = Mock()
        user_input = {"description": "Ontem fiz um curso de Python das 19h às 20h30.", "today": "2026-12-17", "selected_date": "2026-12-15"}
        client.chat.completions.create.return_value = SimpleNamespace(choices=[SimpleNamespace(
            message=SimpleNamespace(content='{"name":"Python","type":"Curso","start":"2026-12-16T19:00","end":"2026-12-16T20:30"}'),
        )])
        with patch.object(web, "_get_client", return_value=client):
            response = TestClient(web.app).post("/api/studies/draft", json=user_input)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["cache-control"], "no-store")
        self.assertEqual(response.json(), {"name": "Python", "type": "Curso", "start": "2026-12-16T19:00", "end": "2026-12-16T20:30"})
        self.assertIn('"hoje_local": "2026-12-17"', client.chat.completions.create.call_args.kwargs["messages"][1]["content"])

    def test_study_draft_handles_missing_and_invalid_times(self):
        client = Mock()
        user_input = {"description": "Estudei Python.", "today": "2026-12-17", "selected_date": "2026-12-17"}
        with patch.object(web, "_get_client", return_value=client):
            for content, status, expected_end in (
                ('{"name":"Python"}', 200, None),
                ('{"start":"2026-12-17T19:00","end":"2026-12-17T18:00"}', 200, None),
                ('{"start":"2026-02-31T09:00"}', 502, None),
            ):
                with self.subTest(content=content):
                    client.chat.completions.create.return_value = SimpleNamespace(choices=[SimpleNamespace(
                        message=SimpleNamespace(content=content),
                    )])
                    response = TestClient(web.app).post("/api/studies/draft", json=user_input)
                    self.assertEqual(response.status_code, status)
                    if status == 200:
                        self.assertEqual(response.json()["end"], expected_end)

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

    def test_playground_returns_metrics_without_chat_history(self):
        request = web.ChatInput(
            message="Pergunta",
            prompt_name="Padrão",
            history=[web.ChatTurn(role="user", content="Anterior")],
        )
        result = AnswerResult(
            answer="Resposta",
            metrics=AnswerMetrics(1.25, 12, 5, 17, 8),
        )
        client = object()
        with (
            patch.object(web, "_get_profile", return_value=DEFAULT_PROMPT_PROFILE),
            patch.object(web, "_get_client", return_value=client),
            patch.object(web, "generate_answer_with_metrics", return_value=result) as generate,
        ):
            response = web.playground(request)

        generate.assert_called_once_with(client, "Pergunta", [], DEFAULT_PROMPT_PROFILE)
        self.assertEqual(response["answer"], "Resposta")
        self.assertEqual(response["metrics"]["total_tokens"], 17)
        self.assertEqual(response["metrics"]["characters"], 8)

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
