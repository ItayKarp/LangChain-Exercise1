from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI


class BasicAgent:
    def __init__(self, chat_repo, tavily_tool):
        self.chat_repo = chat_repo
        self.tavily_tool = tavily_tool
        model = ChatOpenAI(model="gpt-4.1-nano",max_tokens=1000,timeout=30)
        self.llm = create_agent(model=model, tools=[self.tavily_tool],
                                system_prompt="You are a helpful assistant. Answer the user's question clearly and concisely.")


    async def execute(self, query: str, user_id, chat_id):
        chat_history = await self.get_compatible_history(user_id,chat_id,query)

        full_response = ""
        async for event in self.llm.astream_events(
                {"chat_history": chat_history, "query": query},
            version="v2"
        ):
            kind = event["event"]
            if kind == "on_chain_start":
                yield {"type": "start"}

            elif kind == "on_chat_model_stream":
                chunk = event["data"]["chunk"].content
                if chunk:
                    full_response += chunk
                    yield {"type": "token", "content": chunk}

            elif kind == "on_chain_end":
                await self.chat_repo.save_message("assistant", full_response, user_id=user_id, chat_id=chat_id)
                yield {"type": "end"}


    async def get_compatible_history(self, user_id, chat_id):
        raw_history = await self.chat_repo.get_messages(chat_id=chat_id, user_id=user_id)

        history_messages = []
        for msg in raw_history:
            if msg["role"] == "user":
                history_messages.append(HumanMessage(content=msg["content"]))
            else:
                history_messages.append(AIMessage(content=msg["content"]))

        return history_messages