from src.user.dtos import Userschema,Loginschema
from sqlalchemy.orm import session
from fastapi import HTTPException,Request
from pwdlib import PasswordHash
from src.user.model import Usermodel 
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.settings import setttings
from datetime import datetime,timedelta,timezone

hashed_password = PasswordHash.recommended()

def varify_password(plain_password:str,hash:str):
     return hashed_password.verify(plain_password,hash)
    
def hashing_password(password):
    return hashed_password.hash(password)

def register_user(body:Userschema,db:session):
    hash_password = hashing_password(body.password)
    
    check_user = db.query(Usermodel).filter(Usermodel.username == body.username).first()
    if check_user:
        raise HTTPException(409,detail="username already exists")
    check_email = db.query(Usermodel).filter(Usermodel.email == body.email).first()
    if check_email:
        raise HTTPException(409,detail="email already exists")
    
    new_user = Usermodel(name = body.name,
                             username = body.username,
                             email = body.email,
                             hash_password = hash_password)
        
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(body:Loginschema,db:session):
    
    user = db.query(Usermodel).filter(Usermodel.username == body.username).first()
    if not user:
        raise HTTPException(404,detail="username not exists")
        
    if not hashed_password.verify(body.password,user.hash_password):
        raise HTTPException(401,detail="wrong password")
    
    exp_time = datetime.now(timezone.utc) + timedelta(minutes= setttings.ACCESS_TOKEN_EXPIRE_MINUTS)
    
    
    token = jwt.encode({"username":user.username,"exp":exp_time},setttings.SECRET_KEY,setttings.ALGORITHM)
    return token
    
def is_auth(request:Request,db:session):
    try:
        data = request.headers
        token = data.get("authorization")
        if not token:
            raise HTTPException(401,detail="invalid token ")
        token = token.split(" ")[-1]
        
        is_user =jwt.decode(token,setttings.SECRET_KEY,setttings.ALGORITHM)
        
        user_data = db.query(Usermodel).filter(Usermodel.username == is_user.get("username")).first()
        
        return user_data 
    
    
    except InvalidTokenError :
        raise  HTTPException(401,detail="invalid token")
    
def greet_user(name:str,db:session):
    user = db.query(Usermodel).filter(Usermodel.name == name).first()
    if not user:
        return {"greet":"hello, welcome to our community please register yourself"}
    return {"greet":f"hello,{name} please go to the login page"}
