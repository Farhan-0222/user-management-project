from pydantic import BaseModel

class Userschema(BaseModel):
    
    name:str
    username:str
    email:str
    password:str
    
class Userresponseschema(BaseModel):
    id:int
    name:str
    username:str
    
class Loginschema(BaseModel):
    username:str
    password:str
    
    