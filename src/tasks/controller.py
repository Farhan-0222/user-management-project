from sqlalchemy.orm import session
from src.utils.db import get_db
from src.tasks.dtos import Taskschema
from src.tasks.model import Taskmodel
from fastapi import HTTPException
from src.user.model import Usermodel


def create_task(body:Taskschema, db:session,user:Usermodel  ):
    new_task = Taskmodel(title = body.title,
                         discription = body.discription,
                         is_completed = body.is_completed,
                         User_id = user.id
                         
                         )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_tasks(db:session,user:Usermodel):
    data = db.query(Taskmodel).filter(Taskmodel.User_id==user.id).all()
    return data    

def get_task(task_id,db:session,user:Taskmodel):
    data = db.query(Taskmodel).filter(Taskmodel.id == task_id).first()
    if not data:
        raise HTTPException(404,detail="id not found")
    if data.User_id != user.id:
        raise HTTPException(402,detail="you are unaotherized")
    return data    

def update_task(task_id:int,body:Taskschema,db:session,user:Taskmodel):
    data = db.query(Taskmodel).filter(Taskmodel.id == task_id).first()
    if not data:
            raise HTTPException(404,detail="id not found")
    if data.User_id != user.id:
            raise HTTPException(402,detail="you are unaotherized")
    
    for key,value in body:
        setattr(data,key,value)
        
    db.add(data)
    db.commit()
    db.refresh(data)
    return data    

def delete_task(task_id:int,db:session,user:Taskmodel):
    data = db.query(Taskmodel).filter(Taskmodel.id == task_id).first()
    if not data:
            raise HTTPException(404,detail="id not found")
    if data.User_id != user.id:
            raise HTTPException(402,detail="you are unaotherized")
        
    db.delete(data)
    db.commit()
    return 

