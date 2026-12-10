import unittest
from unittest.mock import Mock, patch

import chat_storage


class ChatStorageTests(unittest.TestCase):
    def setUp(self):
        self.collection = Mock()
        patcher = patch.object(
            chat_storage, "get_collection", return_value=self.collection
        )
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_create_conversation_marks_it_shared(self):
        conversation = chat_storage.create_conversation("Minha pergunta", "Resposta", "Padrão")
        self.assertEqual(conversation["visibility"], "shared")
        self.assertEqual(conversation["messages"][0]["content"], "Minha pergunta")
        self.collection.insert_one.assert_called_once_with(conversation)

    def test_list_filters_shared_conversations(self):
        self.collection.find.return_value.sort.return_value.limit.return_value = []
        chat_storage.list_conversations()
        self.collection.find.assert_called_once_with(
            {"visibility": "shared"}, {"visibility": 0, "messages": 0}
        )

    def test_get_update_and_delete_exclude_private_conversations(self):
        chat_storage.get_conversation("conversation")
        self.collection.find_one.assert_called_once_with(
            {"_id": "conversation", "visibility": "shared"}, {"visibility": 0}
        )
        self.collection.update_one.return_value.matched_count = 0
        self.assertFalse(
            chat_storage.append_exchange("conversation", "Oi", "Olá", "Padrão")
        )
        self.assertEqual(
            self.collection.update_one.call_args.args[0],
            {"_id": "conversation", "visibility": "shared"},
        )
        self.collection.delete_one.return_value.deleted_count = 0
        self.assertFalse(chat_storage.delete_conversation("conversation"))
        self.collection.delete_one.assert_called_once_with(
            {"_id": "conversation", "visibility": "shared"}
        )


if __name__ == "__main__":
    unittest.main()
