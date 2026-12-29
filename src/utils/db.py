from sqlalchemy.orm import declarative_base,sessionmaker
from sqlalchemy import create_engine
from src.utils.settings import setttings

Base = declarative_base()
engine = create_engine(url=setttings.DB_CONNECTION)
local_session = sessionmaker(bind=engine)

def get_db():
    session = local_session()
    try:
        yield session
    finally:
        session.close()
    


