import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel

app = FastAPI()

todos = [
    {"id": 1, "task": "Learn FastAPI", "done": False},
]

class Todo(BaseModel):
    task: str
    done: bool = False

@app.get("/todos")
def get_todos(limit: int = Query(default=10, ge=1, le=50)):
    return todos[:limit]

@app.post("/todos")
def add_todo(todo: Todo):
    new_todo = {"id": len(todos) + 1, "task": todo.task, "done": todo.done}
    todos.append(new_todo)
    return new_todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            return{"deleted": todo_id}
    raise HTTPException(status_code=404, detail="Todo not found")

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated: Todo):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["task"] = updated.task
            todo["done"] = updated.done
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.get("/finished")
def get_finished():
        # 1. make an empty list called results
        results = []
        # 2. loop through todos
        for todo in todos:
            if todo["done"] == True:
                results.append(todo)
        # 3. if the todo's "done" is True, add it to results
        # 4. return results
        return results

@app.get("/info")
def info():
    return {"app": os.getenv("APP_NAME")}