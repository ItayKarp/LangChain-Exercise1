from pydantic import BaseModel

class AIQuerySchema(BaseModel):
    prompt: str