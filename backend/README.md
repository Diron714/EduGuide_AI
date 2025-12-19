# EduGuide AI Agent - Backend

FastAPI backend for the EduGuide AI Agent system.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install --only-binary :all: -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the `backend/` directory:

```env
# Database
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=eduguide_db

# OpenAI (optional for now)
OPENAI_API_KEY=sk-your-key-here

# Server
DEBUG=True
PORT=8000
```

### 3. Set Up Database

```bash
# Create database
mysql -u root -p
CREATE DATABASE eduguide_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

# Run schema
mysql -u root -p eduguide_db < database/schema.sql

# Load seed data
mysql -u root -p eduguide_db < database/seed_data.sql
```

### 4. Start Server

```bash
# Option 1: Using Python
python run_server.py

# Option 2: Using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Option 3: Using main.py
python main.py
```

### 5. Access API

- **API Base URL**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/api/health

## 📡 API Endpoints

### Core Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat` | Main AI agent chat endpoint |
| `GET` | `/api/health` | Health check |

### Data Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/universities` | List all universities |
| `GET` | `/api/universities/{id}` | Get university details |
| `GET` | `/api/universities/{id}/courses` | Get courses for university |
| `GET` | `/api/courses/{id}` | Get course details |
| `GET` | `/api/eligibility/{id}` | Get eligibility rules |
| `GET` | `/api/scholarships` | List scholarships |
| `GET` | `/api/universities/{id}/hostels` | Get hostels |
| `GET` | `/api/admission-procedures` | Get admission steps |
| `GET` | `/api/faqs` | Get FAQs |
| `GET` | `/api/streams` | Get A/L streams |

### Tool Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/check-eligibility` | Check eligibility directly |
| `POST` | `/api/calculate-gpa` | Calculate GPA |

## 📁 Project Structure

```
backend/
├── main.py                 # FastAPI application
├── config.py               # Configuration settings
├── run_server.py           # Server startup script
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (create this)
│
├── agent/
│   ├── agent.py           # AI agent (placeholder)
│   └── tools.py           # Utility tools (GPA calculator)
│
├── database/
│   ├── mysql.py           # Database connection & queries
│   ├── schema.sql         # Database schema
│   └── seed_data.sql      # Sample data
│
└── models/
    ├── request_models.py  # Request schemas
    └── response_models.py # Response schemas
```

## 🧪 Testing

### Test Health Endpoint

```bash
curl http://localhost:8000/api/health
```

### Test Chat Endpoint

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is Z-score?"}'
```

### Test Universities Endpoint

```bash
curl http://localhost:8000/api/universities
```

## 🔧 Development

### Enable Debug Mode

Set `DEBUG=True` in `.env` for:
- Auto-reload on code changes
- Detailed error messages
- Development logging

### API Documentation

FastAPI automatically generates interactive API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## ⚠️ Notes

- The AI agent (`agent/agent.py`) is currently a placeholder
- Full agent implementation will be done in Option C
- Database connection is optional - endpoints will work but return placeholder data if DB is not connected

## 📝 Next Steps

1. ✅ Database setup (Step A) - Complete
2. ✅ FastAPI backend (Step B) - Complete
3. ⏭️ AI Agent core logic (Step C) - Next
4. ⏭️ React frontend (Step D) - After Step C

