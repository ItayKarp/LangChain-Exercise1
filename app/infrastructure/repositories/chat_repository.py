import json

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
        await self.mongo_collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$push": {
                "chats" :
                    {
                        "_id": chat_id,
                        "created_at": datetime.now(UTC),
                        "updated_at": datetime.now(UTC),
                        "title": None,
                        "messages" : []
                    }
            }}
        )
        return str(chat_id)

    async def save_message(self, role, message, user_id, chat_id):
        await self.mongo_collection.update_one(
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
        message_data = json.dumps({
            "role": role,
            "content": message,
            "sent_at": datetime.now(UTC).isoformat()
        })

        await self.redis_client.rpush(f"chat:{chat_id}:messages", message_data)
        await self.redis_client.expire(f"chat:{chat_id}:messages", 3600)

    async def get_messages(self, chat_id, user_id):
        key = f"chat:{chat_id}:messages"
        cached = await self.redis_client.lrange(key, -5, -1)
        if cached:
            return [json.loads(msg) for msg in cached]

        result = await self.mongo_collection.find_one(
            {"_id": ObjectId(user_id), "chats._id": ObjectId(chat_id)},
            {"chats.$": 1}
        )
        messages = result["chats"][0]["messages"][-5:]
        for msg in messages:
            serialized = json.dumps({
                "role": msg["role"],
                "content": msg["content"],
                "sent_at": msg["sent_at"].isoformat()
            })
            await self.redis_client.rpush(key, serialized)

        await self.redis_client.expire(key, 3600)

        return messages

    async def get_chats(self, user_id):
        result = await self.mongo_collection.find_one(
            {"_id": ObjectId(user_id)},
            {"chats._id": 1, "chats.title": 1, "_id": 0}
        )
        if not result:
            return []
        return [
            {"chat_id": str(chat["_id"]), "title": chat.get("title")}
            for chat in result.get("chats", [])
        ]

    async def has_title(self, chat_id, user_id):
        result = await self.mongo_collection.find_one(
            {
                "_id":ObjectId(user_id),
                "chats": {
                    "$elemMatch": {
                        "_id": ObjectId(chat_id),
                        "title": None
                    }
                }
            }
        )
        return result is None

    async def save_title(self, chat_id, user_id, title):
        return await self.mongo_collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"chats.$[chat].title": title}},
            array_filters=[{"chat._id": ObjectId(chat_id)}]
        )