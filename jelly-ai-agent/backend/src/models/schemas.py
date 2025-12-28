from pydantic import BaseModel
from typing import List, Optional

class Message(BaseModel):
    sender: str
    content: str
    timestamp: str

class ChatSchema(BaseModel):
    messages: List[Message]

class CodeExecutionRequest(BaseModel):
    language: str
    code: str

class CodeExecutionResponse(BaseModel):
    output: str
    error: Optional[str] = None

class User(BaseModel):
    id: str
    name: str
    email: str

class UserSchema(BaseModel):
    user: User
    preferences: Optional[dict] = None