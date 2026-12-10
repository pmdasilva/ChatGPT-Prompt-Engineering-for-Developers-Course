import os
from datetime import datetime, timezone
from functools import lru_cache
from uuid import uuid4

from pymongo import DESCENDING, MongoClient
from pymongo.collection import Collection


class ChatStorageError(RuntimeError):
    pass


@lru_cache(maxsize=1)
def _collection(uri: str, database_name: str) -> Collection:
    collection = MongoClient(uri, serverSelectionTimeoutMS=5000)[database_name][
        "chat_conversations"
    ]
    collection.create_index([("visibility", 1), ("updated_at", DESCENDING)])
    return collection


def get_collection() -> Collection:
    uri = os.getenv("MONGODB_URI", "").strip()
    database_name = os.getenv("MONGODB_DATABASE", "chatbot").strip()
    if not uri or not database_name:
        raise ChatStorageError(
            "Configure MONGODB_URI e MONGODB_DATABASE para o histórico."
        )
    return _collection(uri, database_name)


def create_conversation(message: str, answer: str, prompt_name: str) -> dict:
    now = datetime.now(timezone.utc)
    conversation = {
        "_id": uuid4().hex,
        "visibility": "shared",
        "title": message[:100],
        "prompt_name": prompt_name,
        "created_at": now,
        "updated_at": now,
        "messages": [
            {"role": "user", "content": message},
            {"role": "assistant", "content": answer},
        ],
    }
    get_collection().insert_one(conversation)
    return conversation


def list_conversations(limit: int = 30) -> list[dict]:
    cursor = get_collection().find(
        {"visibility": "shared"}, {"visibility": 0, "messages": 0}
    )
    return list(cursor.sort("updated_at", DESCENDING).limit(limit))


def get_conversation(conversation_id: str) -> dict | None:
    return get_collection().find_one(
        {"_id": conversation_id, "visibility": "shared"}, {"visibility": 0}
    )


def append_exchange(
    conversation_id: str, message: str, answer: str, prompt_name: str
) -> bool:
    result = get_collection().update_one(
        {"_id": conversation_id, "visibility": "shared"},
        {
            "$push": {
                "messages": {
                    "$each": [
                        {"role": "user", "content": message},
                        {"role": "assistant", "content": answer},
                    ]
                }
            },
            "$set": {"updated_at": datetime.now(timezone.utc), "prompt_name": prompt_name},
        },
    )
    return result.matched_count == 1


def delete_conversation(conversation_id: str) -> bool:
    result = get_collection().delete_one({"_id": conversation_id, "visibility": "shared"})
    return result.deleted_count == 1
