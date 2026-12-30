from pydantic import BaseModel

class Taskschema(BaseModel):
    title:str
    discription:str
    is_completed:bool
    
class Responseschema(BaseModel):
    id:int
    title:str
    discription:str
    is_completed:bool
    
    