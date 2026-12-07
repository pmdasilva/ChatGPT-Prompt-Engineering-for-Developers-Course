import json
import os
from dataclasses import asdict, replace
from functools import lru_cache
from pathlib import Path
from uuid import uuid4

from pymongo import ASCENDING, MongoClient
from pymongo.collection import Collection
from pymongo.errors import DuplicateKeyError

from chatbot import PromptProfile

PROMPT_PROFILES_FILE = Path(__file__).resolve().with_name("prompt_profiles.json")


class PromptStorageError(RuntimeError):
    pass


class DuplicatePromptNameError(PromptStorageError):
    pass


@lru_cache(maxsize=1)
def _mongo_collection(uri: str, database_name: str) -> Collection:
    client = MongoClient(uri)
    collection = client[database_name]["prompt_profiles"]
    collection.create_index("name_key", unique=True)
    return collection


def _get_mongo_collection() -> Collection:
    uri = os.getenv("MONGODB_URI", "").strip()
    if not uri:
        raise PromptStorageError(
            "MONGODB_URI é obrigatória quando PROMPT_STORAGE=mongodb."
        )

    database_name = os.getenv("MONGODB_DATABASE", "chatbot").strip()
    if not database_name:
        raise PromptStorageError("MONGODB_DATABASE não pode estar vazia.")

    return _mongo_collection(uri, database_name)


def _storage_backend() -> str:
    backend = os.getenv("PROMPT_STORAGE", "local").strip().casefold()
    if backend not in {"local", "mongodb"}:
        raise PromptStorageError(
            "PROMPT_STORAGE deve ser definido como 'local' ou 'mongodb'."
        )
    return backend


def load_prompt_profiles() -> list[PromptProfile]:
    if _storage_backend() == "local":
        if not PROMPT_PROFILES_FILE.exists():
            return []

        data = json.loads(PROMPT_PROFILES_FILE.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("O arquivo local de prompts deve conter uma lista.")
        return [PromptProfile(**profile) for profile in data]

    profiles = []
    for document in _get_mongo_collection().find().sort("name", ASCENDING):
        profile_id = str(document.pop("_id"))
        document.pop("name_key", None)
        document["profile_id"] = profile_id
        profiles.append(PromptProfile(**document))
    return profiles


def save_prompt_profile(
    profile: PromptProfile,
    previous_name: str | None = None,
) -> PromptProfile:
    if _storage_backend() == "local":
        profiles = load_prompt_profiles()
        profile_index = next(
            (
                index
                for index, saved_profile in enumerate(profiles)
                if saved_profile.name == previous_name
            ),
            None,
        )
        if previous_name is not None and profile_index is None:
            raise ValueError("O prompt a ser editado não foi encontrado.")

        if any(
            saved_profile.name.casefold() == profile.name.casefold()
            and index != profile_index
            for index, saved_profile in enumerate(profiles)
        ):
            raise DuplicatePromptNameError(profile.name)

        if profile_index is None:
            profiles.append(profile)
        else:
            profiles[profile_index] = profile
        PROMPT_PROFILES_FILE.write_text(
            json.dumps(
                [asdict(saved_profile) for saved_profile in profiles],
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        return profile

    saved_profile = profile
    if saved_profile.profile_id is None:
        saved_profile = replace(saved_profile, profile_id=uuid4().hex)

    document = asdict(saved_profile)
    document["_id"] = saved_profile.profile_id
    document["name_key"] = saved_profile.name.casefold()
    try:
        _get_mongo_collection().replace_one(
            {"_id": saved_profile.profile_id},
            document,
            upsert=True,
        )
    except DuplicateKeyError as error:
        raise DuplicatePromptNameError(profile.name) from error

    return saved_profile
