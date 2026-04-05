from langchain_core.messages import SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from app.core.config import settings

class IntentClassifier:
    def __init__(self):
        pass

    @staticmethod
    async def classify(query: str) -> str:
        llm = ChatOpenAI(model="gpt-4.1-nano", api_key=settings.openai_api_key)

        response = llm.invoke([
            SystemMessage(content="""Classify the user message into one of:
            basic, advanced.
            Respond with only the single word, nothing else."""),
            HumanMessage(content=query)
        ])
        return response.content.strip().lower()