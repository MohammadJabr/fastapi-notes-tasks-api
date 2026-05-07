# Notes & Tasks API

A simple REST API built with FastAPI and SQLite for managing notes and tasks.
Built as a warmup project during my internship at Xario Technologies.


## What is this project?

This is a backend API that allows you to:
- Create, read, update, and delete notes
- Create, read, update, and delete tasks

There is no frontend — you can test it using the built-in docs page at `/docs`.


## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Web framework |
| SQLModel | Database ORM |
| SQLite | Database |
| Pydantic | Data validation |
| Pytest | Testing |


## Project Structure

```
notes-api/
├── app/
│   ├── __init__.py
│   ├── main.py       → API endpoints
│   ├── models.py     → database table definitions
│   ├── schemas.py    → request/response shapes
│   ├── db.py         → database connection
│   └── crud.py       → create, read, update, delete logic
├── tests/
│   ├── __init__.py
│   └── test_notes.py → automated tests
├── requirements.txt
└── README.md
```

## How to Set Up and Run

### 1. Go into the folder
```bash
cd notes-api
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
uvicorn app.main:app --reload
```

### 5. Open the docs
Go to: http://127.0.0.1:8000/docs

## API Endpoints

### Notes

| Method | Path | Description | Status Code |
|---|---|---|---|
| POST | /notes | Create a new note | 201 |
| GET | /notes | Get all notes (supports q, limit, offset) | 200 |
| GET | /notes/{id} | Get one note by id | 200 / 404 |
| PUT | /notes/{id} | Update a note (full update) | 200 / 404 |
| DELETE | /notes/{id} | Delete a note | 200 / 404 |

### Tasks

| Method | Path | Description | Status Code |
|---|---|---|---|
| POST | /tasks | Create a new task | 201 |
| GET | /tasks | Get all tasks | 200 |
| PATCH | /tasks/{id} | Update done status only | 200 / 404 |
| DELETE | /tasks/{id} | Delete a task | 200 / 404 |


## Data Models

### Note
```json
{
    "id": 1,
    "title": "Shopping list",
    "content": "Buy milk and eggs",
    "created_at": "2024-01-01 10:00:00"
}
```

### Task
```json
{
    "id": 1,
    "text": "Go to the gym",
    "done": false,
    "due_date": "2024-02-01"
}
```

---

## Validation and Errors

| Status Code | Meaning |
|---|---|
| 200 | Success |
| 201 | Created successfully |
| 404 | Resource not found |
| 422 | Invalid input data |
| 500 | Server error |

---

## How to Run Tests

```bash
pytest tests/test_notes.py -v
```

Expected output:
```
tests/test_notes.py::test_create_note     PASSED
tests/test_notes.py::test_list_notes      PASSED
tests/test_notes.py::test_note_not_found  PASSED
3 passed
```

## What I Learned

- HTTP fundamentals (methods, status codes, request/response)
- Building REST APIs with FastAPI
- Database management with SQLite and SQLModel
- Data validation with Pydantic
- Writing automated tests with Pytest
- Project structure and code organization
