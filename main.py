from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my first API!"}

@app.get("/about")
def about():
    return {"name": "Patience", "learning": "FastAPI"}

@app.get("/hello/{name}")
def hello(name: str):
    return {"message": "Hello, " + name}

projects = [
    {"id": 1, "name": "Portfolio site", "week": 8},
    {"id": 2, "name": "JS practice", "week": 9},
    {"id": 3, "name": "My first API", "week": 10},
]

@app.get("/projects")
def get_projects():
    return projects

@app.get("/search")
def search(week: int):
    results = []
    for project in projects:
        if project["week"] == week:
            results.append(project)
    return results

class Project(BaseModel):
    name: str
    week: int

@app.post("/projects")
def add_project(project: Project):
    new_project = {"id": len(projects) + 1, "name": project.name, "week": project.week}
    projects.append(new_project)
    return new_project

@app.delete("/projects/{project_id}")
def delete_project(project_id: int):
    for project in projects:
        if project["id"] == project_id:
            projects.remove(project)
            return {"deleted": project_id}
    return {"error": "Project not found"}

@app.put("/projects/{project_id}")
def update_project(project_id: int, updated: Project):
    for project in projects:
        if project["id"] == project_id:
            project["name"] = updated.name
            project["week"] = updated.week
            return project
    return {"error": "Project not found"}