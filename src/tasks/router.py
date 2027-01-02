from fastapi import APIRouter,Depends,status
from src.tasks import controller
from src.tasks.dtos import Taskschema,Responseschema
from sqlalchemy.orm import session
from src.utils.db import get_db
from typing import List
from src.user.model import Usermodel
from src.utils.helpers import is_auth

task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create",response_model=Responseschema,status_code=status.HTTP_201_CREATED)
def create_task(body:Taskschema, db:session = Depends(get_db),user:Usermodel = Depends(is_auth)):
    return controller.create_task(body,db,user)

@task_routes.get("/all_tasks",response_model=List[Responseschema],status_code=status.HTTP_200_OK)
def get_tasks( db:session = Depends(get_db),user:Usermodel = Depends(is_auth)):
    return controller.get_tasks(db,user)

@task_routes.get("/one_task/{task_id}",response_model=Responseschema,status_code=status.HTTP_200_OK)
def get_task(task_id:int, db:session = Depends(get_db),user:Usermodel = Depends(is_auth)):
    return controller.get_task(task_id,db,user)

@task_routes.put("/update_task/{task_id}",response_model=Responseschema,status_code=status.HTTP_201_CREATED)
def update_task(task_id:int,body:Taskschema, db:session = Depends(get_db),user:Usermodel = Depends(is_auth)):
    return controller.update_task(task_id,body,db,user)

@task_routes.delete("/delete_task/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:session = Depends(get_db),user:Usermodel = Depends(is_auth)):
    return controller.delete_task(task_id,db,user)

@task_routes.get("/is_completed",status_code=status.HTTP_200_OK)
def task_status(status:bool, db:session = Depends(get_db),user:Usermodel = Depends(is_auth)):
    return controller.task_status(status,db,user)

