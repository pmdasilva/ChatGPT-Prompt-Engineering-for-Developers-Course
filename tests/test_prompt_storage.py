import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pymongo.errors import DuplicateKeyError

from chatbot import PromptProfile
from prompt_storage import (
    DuplicatePromptNameError,
    PromptStorageError,
    load_prompt_profiles,
    save_prompt_profile,
)


def make_profile(name: str, profile_id: str | None = None) -> PromptProfile:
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
        profile_id=profile_id,
    )


class FakeCursor(list):
    def sort(self, key: str, direction: int):
        return FakeCursor(
            sorted(
                self,
                key=lambda document: document[key],
                reverse=direction < 0,
            )
        )


class FakeCollection:
    def __init__(self, documents=None):
        self.documents = list(documents or [])

    def find(self):
        return FakeCursor(dict(document) for document in self.documents)

    def replace_one(self, query, replacement, upsert):
        for document in self.documents:
            if (
                document["_id"] != query["_id"]
                and document["name_key"] == replacement["name_key"]
            ):
                raise DuplicateKeyError("Duplicate prompt name")

        for index, document in enumerate(self.documents):
            if document["_id"] == query["_id"]:
                self.documents[index] = replacement
                return

        if upsert:
            self.documents.append(replacement)


class PromptStorageTests(unittest.TestCase):
    def test_local_profiles_round_trip_and_edit(self):
        with tempfile.TemporaryDirectory() as directory:
            profiles_path = Path(directory) / "prompt_profiles.json"
            with (
                patch.dict(os.environ, {"PROMPT_STORAGE": "local"}),
                patch("prompt_storage.PROMPT_PROFILES_FILE", profiles_path),
            ):
                saved = save_prompt_profile(make_profile("Tutor"))
                self.assertEqual(load_prompt_profiles(), [saved])

                edited = save_prompt_profile(
                    make_profile("Tutor atualizado", saved.profile_id),
                    previous_name="Tutor",
                )
                self.assertEqual(load_prompt_profiles(), [edited])

    def test_mongodb_profiles_load_and_preserve_document_id(self):
        collection = FakeCollection(
            [
                {
                    "_id": "profile-1",
                    "name_key": "tutor",
                    "name": "Tutor",
                    "description": "Descrição",
                    "instructions": "Instruções",
                    "model": "DeepSeek",
                    "model_version": "deepseek-flash",
                    "temperature": 0.7,
                    "thinking_enabled": True,
                    "reference_count": 0,
                    "max_tokens": 1024,
                }
            ]
        )
        with (
            patch.dict(
                os.environ,
                {"PROMPT_STORAGE": "mongodb", "MONGODB_URI": "mongodb://test"},
            ),
            patch("prompt_storage._get_mongo_collection", return_value=collection),
        ):
            profiles = load_prompt_profiles()
            self.assertEqual(profiles, [make_profile("Tutor", "profile-1")])

            edited = save_prompt_profile(
                make_profile("Novo tutor", profiles[0].profile_id),
                previous_name="Tutor",
            )

        self.assertEqual(edited.profile_id, "profile-1")
        self.assertEqual(collection.documents[0]["name"], "Novo tutor")
        self.assertEqual(collection.documents[0]["name_key"], "novo tutor")

    def test_mongodb_rejects_case_insensitive_duplicate_names(self):
        collection = FakeCollection(
            [
                {
                    "_id": "existing",
                    "name_key": "tutor",
                }
            ]
        )
        with (
            patch.dict(
                os.environ,
                {"PROMPT_STORAGE": "mongodb", "MONGODB_URI": "mongodb://test"},
            ),
            patch("prompt_storage._get_mongo_collection", return_value=collection),
        ):
            with self.assertRaises(DuplicatePromptNameError):
                save_prompt_profile(make_profile("TUTOR"))

    def test_mongodb_configuration_does_not_fall_back_to_local(self):
        with patch.dict(
            os.environ,
            {"PROMPT_STORAGE": "mongodb"},
            clear=True,
        ):
            with self.assertRaisesRegex(PromptStorageError, "MONGODB_URI"):
                load_prompt_profiles()


if __name__ == "__main__":
    unittest.main()
