

class MongoRepository:
    def __init__(self, mongo_client):
        self.mongo_client = mongo_client
        self.db = self.mongo_client["AIChatBots"]
        self.collection = self.db["exercise_1"]

    def save_message(self, query, role):
        self.mongo_client.push()