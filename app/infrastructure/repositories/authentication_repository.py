from bson import ObjectId
from pymongo.errors import DuplicateKeyError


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
        try:
            response = self.users_collection.insert_one({
                "_id": ObjectId(),
                "username":username,
                "email":email,
                "password": password,
                "chats": []
            })
        except DuplicateKeyError:
            raise ValueError("A user with this email or username already exists")
        return str(response.inserted_id)


    def is_refresh_token_valid(self, user_id, jwt_id):
        token_document = self.refresh_tokens_collection.find_one({
            "_id": jwt_id,
            "user_id": user_id
        })

        return token_document is not None


    def get_user_by_username(self, username):
        return self.users_collection.find_one({"username": username})


    def is_user_exist(self, username, email):
        existing_email = self.users_collection.find_one({"email": email})
        if existing_email:
            return True

        existing_username = self.users_collection.find_one({"username": username})
        if existing_username:
            return True

        return False


    def delete_refresh_token(self, jwt_id):
        return self.refresh_tokens_collection.delete_one({"_id": jwt_id})