# DevTrack — Engineering Issue Tracker API

A minimal Django backend API for tracking engineering issues. Engineers can report bugs, assign priorities, and track status.

## How to Run

1. **Install Python 3.10+** and ensure it's available on your PATH.

2. **Install Django:**
   ```
   pip install django
   ```

3. **Navigate to the project directory:**
   ```
   cd "devtrack"
   ```

4. **Start the development server:**
   ```
   python manage.py runserver 8000
   ```

5. The API is now available at `http://127.0.0.1:8000/api/`.

## Endpoints

### Reporters

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/reporters/` | Create a new reporter. Send JSON body with `id`, `name`, `email`, and `team`. |
| GET | `/api/reporters/` | Get all reporters. |
| GET | `/api/reporters/?id=1` | Get a single reporter by ID. Returns 404 if not found. |

### Issues

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/issues/` | Create a new issue. Send JSON body with `id`, `title`, `description`, `status`, `priority`, and `reporter_id`. Returns the issue data plus a `message` field from `describe()`. |
| GET | `/api/issues/` | Get all issues. |
| GET | `/api/issues/?id=1` | Get a single issue by ID. Returns 404 if not found. |
| GET | `/api/issues/?status=open` | Get all issues filtered by status (`open`, `in_progress`, `resolved`, `closed`). |

### Example Request

**POST** `/api/issues/`
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1
}
```

**Response** — 201 Created
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1,
  "created_at": "2026-03-24 18:45:25.823177",
  "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

## Design Decision: JSON File Storage Instead of a Database

Data is persisted in flat JSON files (`reporters.json` and `issues.json`) rather than using Django's ORM with SQLite. This was chosen because the assignment focuses on OOP design patterns (abstract base classes, inheritance, method overriding) and REST endpoint routing — not database modelling. JSON files keep the project simpler to set up (no migrations, no database configuration), make the stored data immediately inspectable by opening the file, and keep the view logic straightforward with plain Python `json.load` / `json.dump` calls.


## Testing
![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)