from app._models.schemas import AIQuerySchema

class AgentOrchestrator:
    def __init__(self, intent_classifier, chat_repo):
        self.intent_classifier = intent_classifier
        self.chat_repo = chat_repo

    async def run(self, user_id: str, body: AIQuerySchema):

        chat_id = await self.chat_repo.create_chat(user_id) if not body.chat_id else body.chat_id
        await self.chat_repo.save_message(user_id=user_id, chat_id=chat_id, role="user", message=body.prompt)

        mode = await self.intent_classifier.classify(body.prompt)

        match mode:
            case "advanced":
                return AdvancedAgent.run(user_id, chat_id, body.prompt)
            case _:
                return BasicAgent.run(user_id, chat_id, body.prompt)