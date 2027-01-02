from sqlalchemy.orm import session
from src.tasks.dtos import Taskschema
from src.tasks.model import Taskmodel
from fastapi import HTTPException
from src.user.model import Usermodel


def create_task(body:Taskschema, db:session,user:Usermodel):
    new_task = Taskmodel(title = body.title,
                         discription = body.discription,
                         is_completed = body.is_completed,
                         user_id = user.id
                         )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_tasks(db:session,user:Usermodel):
    data = db.query(Taskmodel).filter(Taskmodel.user_id == user.id).all()
    return data    

def get_task(task_id,db:session,user:Usermodel):
    data = db.query(Taskmodel).filter(Taskmodel.id == task_id).first()
    if not data:
        raise HTTPException(404,detail="id not found")
    if data.user_id != user.id:
        raise HTTPException(403,"you are not permitted to do this task")
    
    return data    

def update_task(task_id:int,body:Taskschema,db:session,user:Usermodel):
    data = db.query(Taskmodel).filter(Taskmodel.id == task_id).first()
    if not data:
            raise HTTPException(404,detail="id not found")
    if data.user_id != user.id:
            raise HTTPException(403,"you are not permitted to do this task")
    
    for key,value in body:
        setattr(data,key,value)
        
    db.add(data)
    db.commit()
    db.refresh(data)
    return data    

def delete_task(task_id:int,db:session,user:Usermodel):
    data = db.query(Taskmodel).filter(Taskmodel.id == task_id).first()
    if not data:
            raise HTTPException(404,detail="id not found")
    
    if data.user_id != user.id:
            raise HTTPException(403,"you are not permitted to do this task")    
        
    db.delete(data)
    db.commit()
    return 


def task_status(status:bool,db:session,user:Usermodel):
    raw_data = db.query(Taskmodel).filter(Taskmodel.user_id == user.id).all()
    data = [task for task in raw_data if task.is_completed==status ]
    if status == True:
        if not data :
                return {"msg":"no completed tasks "}
        return data 
    if status == False:
            if not data :
                    return {"msg":"all tasks are completed tasks "}
            return data     
    
    
    

