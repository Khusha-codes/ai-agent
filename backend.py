# step1 ->import database objects

from database import init_db, Tasks, get_db
import datetime as dt

init_db

# step3 -> create data contracts using Pydantic modals

from pydantic import BaseModel

# task add

class taskrequest(BaseModel) :
    task_name: str
    time_task: dt.time
    date_task: dt.datetime

class taskresponce(BaseModel) :
    id: int
    task_name: str
    time: dt.datetime
    canceled: bool
    created_at: dt.datetime

# cancel task

class canceltaskrequest(BaseModel) :
    task_name: str
    date_task: dt.datetime

class canceltaskresponce(BaseModel) :
    id: int
    task_name: str
    time: dt.datetime
    canceled: bool
    created_at: dt.datetime


# step2 -> create fastapi application and endpoints pseudo code

from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import session

app = FastAPI()

#  schedule task
@app.post("/Schedule_task/")
def schedule_task(request:taskrequest, db :session = Depends(get_db)):
    new_task = Task(
        task_name=request.task_name,
        task_time=request.time_task,
        task_date=request.date_task
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    new_task_return_obj = taskresponce(
    new_task.id,
    new_task.task_name,
    new_task.time,
    new_task.canceled,
    new_task.created_at
    )
    return new_task_return_obj

# cancel task

from sqlalchemy import select

@app.post("/Cancel_task/")
def Cancel_task(request:canceltaskrequest, db :session = Depends(get_db)):
    select(Tasks)
    .where(Tasks.task_name == request.task_name)
    .where(Tasks.time >= request.task_time)
    .where(Tasks.time <= request.task_time)
    .where(Tasks.canceled == False)
    return

    Tasks = result.scalars().all()
    if not Tasks:
        return HTTPException(status_code=404, detail="no matching task found in schedule")

    for Task in Tasks:
        Task.canceled == True

    db.commit()

    return canceltaskrequest(canceled_count=len(Tasks))
# list task
@app.post("/list_task/")
def list_task(request:taskrequest, db :session = Depends(get_db)):

    return

# step3 -> create data contracts usingPyndamyc modals

# step4 -> write actual code

# step5 -> streamlit dashboard testing