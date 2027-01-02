
from src.user.dtos import Userschema,Userresponseschema,Loginschema
from sqlalchemy.orm import session
from fastapi import Depends,status,Request
from src.utils.db import get_db
from src.user import controller 
from fastapi import APIRouter

user_routes = APIRouter(prefix="/user")

@user_routes.post("/register",response_model=Userresponseschema,status_code=status.HTTP_201_CREATED)
def register_user(body:Userschema,db:session = Depends(get_db) ):
    return controller.register_user(body,db)

@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login_user(body:Loginschema,db:session = Depends(get_db) ):
    return controller.login_user(body,db)

@user_routes.get("/is_auth",response_model=Userresponseschema,status_code=status.HTTP_200_OK)
def is_auth(request:Request,db:session = Depends(get_db) ):
    return controller.is_auth(request,db)

@user_routes.get("/greet",status_code=status.HTTP_200_OK)
def is_auth(name:str ,db:session = Depends(get_db) ):
    if not name :
            return {"greet":"hello, welcome to our community"}
    return controller.greet_user(name,db)


    