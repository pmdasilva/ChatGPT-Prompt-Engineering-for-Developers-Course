import unittest
from datetime import date, timedelta
from types import SimpleNamespace
from unittest.mock import Mock, patch

from fastapi.testclient import TestClient
from pymongo.errors import DuplicateKeyError

import app
import challenges
from challenges import daily_challenge, progress


class ChallengeTests(unittest.TestCase):
    def test_daily_challenge_is_stable_and_distinct_by_day_and_subject(self):
        day = date(2026, 12, 11)
        challenge = daily_challenge("python", day)
        self.assertEqual(challenge, daily_challenge("python", day))
        self.assertNotEqual(challenge["id"], daily_challenge("javascript", day)["id"])
        self.assertNotEqual(challenge["id"], daily_challenge("python", date(2026, 12, 12))["id"])
        with self.assertRaises(ValueError):
            daily_challenge("other", day)

    def test_progress_advances_at_100_xp(self):
        self.assertEqual(progress(3)["level_xp"], 75)
        self.assertEqual(progress(4)["level"], 2)
        self.assertEqual(progress(4)["level_xp"], 0)

    def test_expanded_rotation_and_existing_challenges(self):
        for subject in challenges.CHALLENGES:
            titles = {
                daily_challenge(subject, challenges.EXPANDED_CHALLENGES_START + timedelta(days=offset))["title"]
                for offset in range(10)
            }
            self.assertEqual(len(titles), 10)
            previous_day = challenges.EXPANDED_CHALLENGES_START - timedelta(days=1)
            self.assertEqual(
                daily_challenge(subject, previous_day)["title"],
                challenges.CHALLENGES[subject][previous_day.toordinal() % 3][0],
            )

    def test_completion_is_inserted_once(self):
        collection = Mock()
        collection.insert_one.side_effect = [None, DuplicateKeyError("duplicate")]
        with patch.object(challenges, "get_collection", return_value=collection):
            challenge = daily_challenge("python")
            self.assertTrue(challenges.save_completion(challenge, "código", "Correto"))
            self.assertFalse(challenges.save_completion(challenge, "código", "Correto"))
        self.assertEqual(collection.insert_one.call_args.args[0]["_id"], challenge["id"])

    def test_reviews_only_save_correct_responses(self):
        challenge = daily_challenge("python")
        submission = {"subject": "python", "challenge_id": challenge["id"], "answer": "resposta"}
        model = Mock()
        model.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content='{"correct": false, "feedback": "Incorreto", "example": "Exemplo"}'))]
        )
        with patch.object(app, "_get_client", return_value=model), \
             patch.object(challenges, "get_completion", return_value=None), \
             patch.object(challenges, "get_progress", return_value=progress(0)), \
             patch.object(challenges, "save_completion", return_value=True) as save:
            client = TestClient(app.app)
            result = client.post("/api/challenges/review", json=submission)
            self.assertEqual(result.status_code, 200)
            self.assertFalse(result.json()["awarded"])
            save.assert_not_called()
            model.chat.completions.create.return_value.choices[0].message.content = '{"correct": true, "feedback": "Correto"}'
            result = client.post("/api/challenges/review", json=submission)
            self.assertEqual(result.status_code, 200)
            self.assertTrue(result.json()["awarded"])
            save.assert_called_once()
            model.chat.completions.create.return_value.choices[0].message.content = '{"correct": "true", "feedback": "Correto"}'
            with self.assertLogs(app.logger, level="ERROR"):
                self.assertEqual(client.post("/api/challenges/review", json=submission).status_code, 502)
            model.chat.completions.create.return_value.choices[0].message.content = '{"correct": false, "feedback": "Incorreto"}'
            with self.assertLogs(app.logger, level="ERROR"):
                self.assertEqual(client.post("/api/challenges/review", json=submission).status_code, 502)
            save.assert_called_once()

    def test_daily_route_returns_progress_and_disables_caching(self):
        with patch.object(challenges, "get_completion", return_value=None), \
             patch.object(challenges, "get_progress", return_value=progress(1)):
            response = TestClient(app.app).get("/api/challenges/daily?subject=javascript")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["cache-control"], "no-store")
        self.assertEqual(response.json()["challenge"]["subject"], "javascript")
        self.assertEqual(response.json()["progress"]["xp"], 25)
        self.assertTrue(response.json()["storage_available"])

    def test_daily_challenge_remains_available_when_storage_is_down(self):
        with patch.object(challenges, "get_completion", side_effect=challenges.chat_storage.ChatStorageError("offline")), \
             self.assertLogs(app.logger, level="ERROR"):
            response = TestClient(app.app).get("/api/challenges/daily?subject=python")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["challenge"]["subject"], "python")
        self.assertIsNone(response.json()["progress"])
        self.assertFalse(response.json()["storage_available"])

    def test_review_rejects_stale_and_completed_challenges(self):
        client = TestClient(app.app)
        submission = {"subject": "python", "challenge_id": "old", "answer": "resposta"}
        self.assertEqual(client.post("/api/challenges/review", json=submission).status_code, 409)
        submission["challenge_id"] = daily_challenge("python")["id"]
        with patch.object(challenges, "get_completion", return_value={"_id": submission["challenge_id"]}):
            self.assertEqual(client.post("/api/challenges/review", json=submission).status_code, 409)

    def test_past_challenge_can_be_loaded_and_reviewed(self):
        day = date(2026, 12, 11)
        challenge = daily_challenge("python", day)
        model = Mock()
        model.chat.completions.create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content='{"correct": false, "feedback": "Incorreto", "example": "Exemplo"}'))]
        )
        with patch.object(app, "_get_client", return_value=model), \
             patch.object(challenges, "get_completion", return_value=None), \
             patch.object(challenges, "get_progress", return_value=progress(0)), \
             patch.object(app, "datetime") as clock:
            clock.now.return_value.date.return_value = day + timedelta(days=1)
            client = TestClient(app.app)
            response = client.get(f"/api/challenges/daily?subject=python&day={day.isoformat()}")
            self.assertEqual(response.json()["challenge"], challenge)
            response = client.post("/api/challenges/review", json={
                "subject": "python", "challenge_id": challenge["id"], "answer": "resposta",
            })
            self.assertEqual(response.status_code, 200)
            messages = model.chat.completions.create.call_args.kwargs["messages"]
            self.assertIn(challenge["description"], messages[-1]["content"])

    def test_future_or_other_subject_challenges_are_rejected(self):
        client = TestClient(app.app)
        future = date(9999, 1, 1)
        self.assertEqual(client.get(f"/api/challenges/daily?subject=python&day={future}").status_code, 422)
        for challenge_id in (f"{future}:python", daily_challenge("javascript")["id"]):
            response = client.post("/api/challenges/review", json={
                "subject": "python", "challenge_id": challenge_id, "answer": "resposta",
            })
            self.assertEqual(response.status_code, 409)


if __name__ == "__main__":
    unittest.main()