import datetime as dt

from sqlalchemy import Boolean, column, DateTime, Integer, String, create_engine
from sqlalchemy.orm import session, declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./appointment_db.db"

engine = create_engine(DATABASE_URL,connect_args={"check_same_thread":False})
sessionlacal = sessionmaker(autocommit = False, autoflush= False, bind= engine)

base = declarative_base()

class Task(base):
    _tablename_ = "Task"
    id = column(Integer, primary_key=True,index=True)
    task_name = column(String,index=True)
    time = column(DateTime,index=True)
    canceled = column(Boolean,default=False)
    created_at = column(DateTime, default=dt.datetime.utcnow)

def init_db() -> None:
    base.metadata.create_all(bind=engine)

init_db()

