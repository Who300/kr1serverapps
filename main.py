from models import *
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, Response, JSONResponse


app = FastAPI()

user1 = User(name="Фёдор Ковалёв", id=1, age=19)

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}


@app.get("/1.2/", response_class=HTMLResponse)
async def say_hello():
    with open("index.html", "r", encoding="utf-8") as f:
        data = f.read()
    return HTMLResponse(content=data)

@app.post("/calculate/")
async def calculator(user: Request):
    return {"result": int(user.num1) + int(user.num2)}

@app.get("/1.4/")
async def get_user():
    return user1.dict()

@app.post("/1.5/")
async def isadult(user: User):
    name = str(user.name)
    age = int(user.age)
    if age >= 18:
        is_adult = True
    else:
        is_adult = False
    return {"result": f"name: {name} age: {age} is_adult: {is_adult}"}

@app.post("/Feedback/")
async def Feedback_receive(user: Feedback):
    name = str(user.name)
    message = str(user.message)
    with open("saves.txt", "a", encoding="utf-8") as file:
        file.write(f"\nname :{name} \nmessage: {message};\n")
    return {"result": f"{name}, ваш отзыв был сохранён"}