from fastapi import Request,HTTPException,Depends
from src.user.model import Usermodel
from src.utils.settings import setttings
from sqlalchemy.orm import session
import jwt 
from jwt.exceptions import InvalidTokenError
from src.utils.db import get_db



def is_auth(request:Request,db:session = Depends(get_db)):
    try:
        data = request.headers
        token = data.get("authorization")
        if not token:
            raise HTTPException(401,detail="invalid token")
        
        token = token.split(" ")[-1]
        
        is_user =jwt.decode(token,setttings.SECRET_KEY,setttings.ALGORITHM)
        
        user = db.query(Usermodel).filter(Usermodel.username == is_user.get("username")).first()
        
        return user 
    except InvalidTokenError :
        raise  HTTPException(401,detail="invalid token")
    