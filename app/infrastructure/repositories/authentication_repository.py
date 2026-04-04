from bson import ObjectId


class AuthenticationRepository:
    def __init__(self, mongo_client):
        self.client = mongo_client
        self.db = self.client["AIChatBots"]
        self.refresh_tokens_collection = self.db["refresh_tokens"]
        self.users_collection = self.db["exercise_1"]


    def save_refresh_token(self, user_id, jwt_id, expiration_time):
        self.refresh_tokens_collection.update_one(
            {"_id": jwt_id},
            {"$set": {
                "user_id": str(user_id),
                "expiration_time": expiration_time
            }},
            upsert=True
        )

    def save_new_user(self, username, email, password):
        response = self.users_collection.insert_one({
            "_id": ObjectId(),
            "username":username,
            "email":email,
            "password": password,
            "chats": []
        })
        return str(response.inserted_id)


    def is_refresh_token_valid(self, user_id, jwt_id):
        token_document = self.refresh_tokens_collection.find_one({
            "_id": jwt_id,
            "user_id": user_id
        })

        return token_document is not None


    def get_user_by_username(self, username):
        return self.users_collection.find_one({"username": username})