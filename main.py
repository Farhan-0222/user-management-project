from fastapi import FastAPI
from src.utils.db import Base,engine
from src.tasks.model import Taskmodel
from src.tasks.dtos import Taskschema
from src.tasks.router import task_routes
from src.user.router import user_routes
from src.user.model import Usermodel

Base.metadata.create_all(engine)

app = FastAPI()

app.include_router(task_routes)
app.include_router(user_routes)

@app.get("/")
def home():
    return "home"