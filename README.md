# To-Do API

A REST API for managing to-dos, built with FastAPI and a Postgres database. You can create, read, update and delete tasks, and the data stays saved even when the server restarts.

**Live API docs:** https://fastapi-practice-q8n8.onrender.com/docs

The API runs on a free hosting plan, so the first request after a quiet period can take up to 50 seconds while the server wakes up.

## Endpoints

| Method | Path | What it does |
|--------|------|--------------|
| GET | /todos | List to-dos (optional `limit`, 1 to 50) |
| POST | /todos | Add a new to-do |
| GET | /todos/{id} | Get one to-do |
| PUT | /todos/{id} | Update a to-do |
| DELETE | /todos/{id} | Delete a to-do |
| GET | /finished | List completed to-dos |

Missing to-dos return a proper `404` error, and bad values are rejected with a clear message.

## Built with

- Python and FastAPI
- SQLModel with Postgres (Neon)
- Deployed on Render

## Run it on your computer

1. Clone the repo and open the folder.
2. Create a virtual environment with `python -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1`.
3. Install the packages with `pip install -r requirements.txt`.
4. Create a free Postgres database (for example on Neon). Then create a file called `.env` containing `DATABASE_URL=your-connection-string`.
5. Start the server with `uvicorn todo:app --reload`.
6. Open http://127.0.0.1:8000/docs to try it.

## About

Built by Patience as part of my self-taught journey into AI product development. GitHub: [pey-codes](https://github.com/pey-codes)