# 🎓 EduGuide AI Agent

**An Intelligent Assistant for A/L to University Transition in Sri Lanka**

A complete AI-powered system helping Sri Lankan students navigate the transition from Advanced Level (A/L) examinations to university education.

---

## ✨ Features

- 🤖 **Intelligent AI Agent** - Understands natural language queries
- 🎯 **Eligibility Checking** - Z-score and course eligibility verification
- 📚 **University Information** - Comprehensive database of Sri Lankan universities
- 💰 **Scholarship Guidance** - Mahapola, bursaries, and merit scholarships
- 🏠 **Hostel Information** - Accommodation details and application processes
- 📊 **GPA Calculator** - University grade point calculation
- 💬 **Natural Conversations** - Chat-based interface with context awareness

---

## 🏗️ Architecture

- **Frontend**: React.js with Apple-inspired UI
- **Backend**: Python FastAPI
- **AI Agent**: Hybrid NLP (OpenAI + Rule-based)
- **Database**: MySQL with verified UGC data

---

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- Node.js 18+
- MySQL 8.0+ (optional)
- OpenAI API key (optional)

### 1. Backend Setup

```bash
cd backend

# Install dependencies
pip install --only-binary :all: -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your configuration

# Start server
python run_server.py
```

Backend runs at: http://localhost:8000

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
echo "REACT_APP_API_URL=http://localhost:8000/api" > .env

# Start development server
npm start
```

Frontend runs at: http://localhost:3000

### 3. Database Setup (Optional)

```bash
# Create database
mysql -u root -p
CREATE DATABASE eduguide_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

# Run schema
mysql -u root -p eduguide_db < backend/database/schema.sql

# Load seed data
mysql -u root -p eduguide_db < backend/database/seed_data.sql
```

---

## 📁 Project Structure

```
EduGuide AI/
├── backend/          # FastAPI backend + AI agent
├── frontend/         # React frontend
└── docs/            # Documentation
```

---

## 🎯 Supported Queries

- "What is Z-score?"
- "Am I eligible for University of Colombo Computer Science with Z-score 1.85?"
- "How do I apply for university?"
- "Tell me about Mahapola scholarship"
- "Calculate my GPA"
- And many more...

---

## 📚 Documentation

- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)
- [Database Setup](backend/database/README.md)
- [API Documentation](http://localhost:8000/docs) (when server is running)

---

## 🎓 Academic Project

This is a **final-year level academic project** suitable for:
- University evaluation
- Viva/presentation
- Academic report submission
- Demonstration

---

## 📝 License

Academic project - For educational purposes

---

## 🙏 Acknowledgments

- UGC (University Grants Commission) for admission guidelines
- Sri Lankan universities for official data
- OpenAI for AI capabilities

---

**Built with ❤️ for Sri Lankan students** 🎓

