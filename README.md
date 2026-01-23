# Issue Tracker API

A simple Issue Tracker API built with FastAPI for learning purposes. Manage issues with CRUD operations, priority levels, and status tracking.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher

### Installation

1. **Navigate to project directory**:
   ```bash
   cd /Projects/FastAPI
   ```

2. **Create and activate virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

4. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```

5. **Access the API**:
   - API: http://localhost:8000
   - Interactive Docs: http://localhost:8000/docs


## 🏗️ Project Structure

```
FastAPI/
├── app/
│   ├── middleware/timing.py   # Request timing
│   ├── routes/issues.py       # Issue endpoints
│   ├── schemas.py             # Data models
│   └── storage.py             # JSON storage
├── data/issues.json           # Data file
├── main.py                    # Entry point
└── requirement.txt            # Dependencies
```

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/issues/` | Get all issues |
| POST | `/api/v1/issues` | Create new issue |
| GET | `/api/v1/issues/{id}` | Get issue by ID |
| PUT | `/api/v1/issues/{id}` | Update issue |
| DELETE | `/api/v1/issues/{id}` | Delete issue |

## 📝 Usage 

Use the default interactive docs at http://localhost:8000/docs to test the API.

## 📊 Data Models

### Priority Levels
- `low`
- `medium` (default)
- `high`

### Status Options
- `open` (default)
- `in_progress`
- `closed`

### Issue Schema
```json
{
  "title": "string (3-100 chars, required)",
  "description": "string (5-1000 chars, required)",
  "priority": "low | medium | high (optional)",
  "status": "open | in_progress | closed (optional)"
}
```

## 🔧 Features

- ✅ CRUD operations for issues
- ✅ Data validation with Pydantic
- ✅ Request timing middleware
- ✅ CORS enabled
- ✅ Auto-generated API docs
- ✅ JSON file storage

---
