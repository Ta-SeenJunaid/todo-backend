# 📝 Todo Backend API

A simple, production-ready **Todo Backend** with full CRUD functionality, pagination, and interactive Swagger documentation.

Built with:
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **Docker**

You can run everything with **one Docker command**.

---

## 🚀 Features

- Create, Read, Update, Delete Todos
- Pagination support
- Auto-generated Swagger UI with execution support
- SQLite database (no setup required)
- Dockerized for easy local development

---

## 📦 API Endpoints

### Base URL
```
http://localhost:8000
```

### Swagger UI
```
http://localhost:8000/docs
```

### Endpoints

| Method | Endpoint | Description |
|------|---------|-------------|
| GET | /todos?page=1&limit=10 | Get paginated todos |
| GET | /todos/{id} | Get todo by ID |
| POST | /todos | Create a todo |
| PUT | /todos/{id} | Update a todo |
| DELETE | /todos/{id} | Delete a todo |

---

## 📄 Request / Response Format

### Create Todo (POST `/todos`)
```json
{
  "title": "My Task",
  "description": "Do something",
  "is_completed": false
}
```

### Response
```json
{
  "id": 1,
  "title": "My Task",
  "description": "Do something",
  "is_completed": false,
  "created_at": "2026-01-01T10:00:00",
  "updated_at": "2026-01-01T10:00:00"
}
```

---

## 🐳 Run with Docker

### Build image
```bash
docker build -t todo-api .
```

### Run container
```bash
docker run -p 8000:8000 todo-api
```

Open Swagger:
```
http://localhost:8000/docs
```

---

## 🛑 Stop the Container

If running in foreground:
```
Ctrl + C
```

If running in background:
```bash
docker ps
docker stop <container_id>
docker rm <container_id>
```

One-liner:
```bash
docker ps -q --filter ancestor=todo-api | xargs docker stop | xargs docker rm
```

---

## 🛠 Development (Without Docker)

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## 📁 Project Structure

```
.
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

---

## 📜 License

MIT License
