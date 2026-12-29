from src.utils.db import Base
from sqlalchemy import String,Column,Integer

class Usermodel(Base):
    __tablename__ = "user_table"
    
    id = Column(Integer,primary_key=True)
    name = Column(String)
    username = Column(String,nullable=False)
    email = Column(String)
    hash_password = Column(String,nullable=False)
    
    