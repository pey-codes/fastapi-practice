import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel

app = FastAPI()
from sqlmodel import SQLModel, Field, Session, create_engine, select

DATABASE_URL = os.getenv("DATABASE_URL").replace("postgresql://", "postgresql+psycopg://", 1)
engine = create_engine(DATABASE_URL)

class TodoItem(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    task: str
    done: bool = False

SQLModel.metadata.create_all(engine)

class Todo(BaseModel):
    task: str
    done: bool = False

@app.get("/info")
def info():
    return {"app": os.getenv("APP_NAME")}

@app.get("/todos")
def get_todos(limit: int = Query(default=10, ge=1, le=50)):
    with Session(engine) as session:
        return session.exec(select(TodoItem).order_by(TodoItem.id).limit(limit)).all()


@app.post("/todos")
def add_todo(todo: Todo):
    item = TodoItem(task=todo.task, done=todo.done)
    with Session(engine) as session:
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    with Session(engine) as session:
        item = session.get(TodoItem, todo_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        return item

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    with Session(engine) as session:
        item = session.get(TodoItem, todo_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        session.delete(item)
        session.commit()
        return {"deleted": todo_id}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated: Todo):
    with Session(engine) as session:
        item = session.get(TodoItem, todo_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Todo not found")
        item.task = updated.task
        item.done = updated.done
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

@app.get("/finished")
def get_finished():
    with Session(engine) as session:
        return session.exec(select(TodoItem).where(TodoItem.done == True)).order_by(TodoItem.id).all()