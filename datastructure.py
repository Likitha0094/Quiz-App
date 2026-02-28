from sqlalchemy import create_engine,Column,String,Integer
from sqlalchemy.orm import declarative_base

db_url = "mysql+pymysql://root:root@localhost/students"

engine = create_engine(db_url)
Base = declarative_base()


class User(Base):
    __tablename__ = "registraiton"
    id = Column(Integer,primary_key = True)
    name = Column(String(15))
    email = Column(String(50),unique = True)
    password = Column(String(300))

Base.metadata.create_all(engine)


class java_questions(Base):
    __tablename__ = "java_question"
    id = Column(Integer,primary_key=True)
    que = Column(String(200))
    ans_1 = Column(String(200))
    ans_2 = Column(String(200))
    ans_3 = Column(String(200))
    ans_4 = Column(String(200))




