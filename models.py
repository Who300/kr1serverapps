
from pydantic import BaseModel


class MessageResponse(BaseModel):
    message: str

class Request(BaseModel):
    num1: int
    num2: int

class User(BaseModel):
    name: str
    id: int
    age: int


class Feedback(BaseModel):
    name: str
    message: str
