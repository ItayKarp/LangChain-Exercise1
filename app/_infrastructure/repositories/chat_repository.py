from bson import ObjectId
from datetime import datetime,UTC


class ChatRepository:
    def __init__(self, mongo_client, redis_client):
        self.mongo_client = mongo_client
        self.redis_client = redis_client
        self.mongo_db = self.mongo_client["AIChatBots"]
        self.mongo_collection = self.mongo_db["exercise_1"]

    async def create_chat(self, user_id):
        chat_id = ObjectId()
        self.mongo_collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$push": {
                "chats" :
                    {
                        "_id": chat_id,
                        "created_at": datetime.now(UTC),
                        "updated_at": datetime.now(UTC),
                        "messages" : []
                    }
            }}
        )
        return str(chat_id)

    async def save_message(self, role, message, user_id, chat_id):
        self.mongo_collection.update_one(
            {"_id": ObjectId(user_id)},
            {
                "$push": {"chats.$[chat].messages": {
                    "_id": ObjectId(),
                    "role": role,
                    "content": message,
                    "sent_at": datetime.now(UTC)
                }},
                "$set": {"chats.$[chat].updated_at": datetime.now(UTC)}
            },
            array_filters=[{"chat._id": ObjectId(chat_id)}]
        )

