# 📝 Notes API

A RESTful Notes API built with **FastAPI**, **SQLAlchemy**, and **PostgreSQL**.

This project was built to learn backend development concepts such as REST APIs, database relationships, CRUD operations, pagination, searching, and soft deletes.

---

## 🚀 Features

- Create, Read, Update and Delete Notes
- Soft Delete (Archive Notes)
- Search Notes by Title
- Pagination
- Sort Notes by Latest
- Automatic Created & Updated Timestamps
- Categories using SQLAlchemy Relationships
- Interactive API Documentation (Swagger UI)

---

## 🛠 Tech Stack

- Python 3
- FastAPI
- SQLAlchemy 2.0
- PostgreSQL
- Pydantic

---

## 📂 Project Structure

```
notes_api/
│
├── app/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── schemas.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/notes-api.git
```

Move into the project:

```bash
cd notes-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it (Windows):

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🗄 Database

Create a PostgreSQL database named:

```
notes_api
```

Update the connection string in `database.py` with your PostgreSQL credentials.

---

## ▶️ Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

ReDoc Documentation:

```
http://127.0.0.1:8000/redoc
```

---

## 📌 API Endpoints

### Notes

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/notes` | Create a new note |
| GET | `/notes` | Get all notes |
| GET | `/notes/{id}` | Get a note by ID |
| PUT | `/notes/{id}` | Update a note |
| DELETE | `/notes/{id}` | Archive a note |

### Categories

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/categories` | Create a category |
| GET | `/categories/{id}` | Get a category with its notes |

---

## 📚 Concepts Practiced

- REST API Design
- CRUD Operations
- SQLAlchemy ORM
- One-to-Many Relationships
- FastAPI Dependency Injection
- Request & Response Validation
- Pagination
- Search
- Sorting
- Soft Delete
- Automatic Timestamps

---

## 🎯 Future Improvements

- User Authentication (JWT)
- User Accounts
- Tags
- File Attachments
- Docker Support
- Alembic Migrations
- Unit Testing

---

## 👨‍💻 Author

**Anany Sharma**

Built as part of my backend development learning journey using FastAPI and PostgreSQL."# notes-api" 
