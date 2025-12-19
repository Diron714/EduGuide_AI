# 🚀 How to Start EduGuide AI Agent

## Quick Start Guide

### Step 1: Start Backend Server

Open **Terminal 1** (PowerShell or Command Prompt):

```bash
cd "C:\Users\Diron\Desktop\EduGuide AI\backend"
python run_server.py
```

**Expected Output:**
```
============================================================
Starting EduGuide AI Agent v1.0.0
============================================================
[OK] Database connection pool created successfully
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Backend will be available at:** http://localhost:8000
**API Documentation:** http://localhost:8000/docs

---

### Step 2: Start Frontend Server

Open **Terminal 2** (New PowerShell or Command Prompt window):

```bash
cd "C:\Users\Diron\Desktop\EduGuide AI\frontend"
npm start
```

**Expected Output:**
```
Compiled successfully!

You can now view eduguide-ai-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

**Frontend will automatically open at:** http://localhost:3000

---

## ✅ Verification

### Check Backend
- Open: http://localhost:8000/api/health
- Should return: `{"status":"healthy","database":"...","version":"1.0.0"}`

### Check Frontend
- Open: http://localhost:3000
- Should show: Welcome screen with "EduGuide AI" title

---

## 🎯 Using the Application

1. **Welcome Screen**: You'll see quick action buttons
2. **Type a Message**: Use the input bar at the bottom
3. **Send**: Press Enter or click the send button (→)
4. **AI Response**: Wait for the typing indicator, then see the response

### Example Queries:
- "What is Z-score?"
- "Am I eligible for University of Colombo Computer Science with Z-score 1.85?"
- "How do I apply for university?"
- "Tell me about Mahapola scholarship"

---

## ⚠️ Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Change port in backend/.env
PORT=8001
```

**Module not found:**
```bash
cd backend
pip install --only-binary :all: -r requirements.txt
```

**Database connection error:**
- This is OK! The server works without MySQL
- Some features (eligibility checks) need database
- For full functionality, set up MySQL

### Frontend Issues

**Port 3000 already in use:**
- React will ask to use a different port (e.g., 3001)
- Click "Y" to accept

**Module not found:**
```bash
cd frontend
npm install
```

**Cannot connect to backend:**
- Make sure backend is running on port 8000
- Check `frontend/.env` has: `REACT_APP_API_URL=http://localhost:8000/api`
- Check CORS is enabled in backend

---

## 🛑 Stopping Servers

### Stop Backend
- In Terminal 1: Press `Ctrl + C`

### Stop Frontend
- In Terminal 2: Press `Ctrl + C`

---

## 📝 Notes

- **Backend** must be running before frontend can connect
- **Both servers** need to run simultaneously
- **Database** is optional (server works without it)
- **OpenAI API** is optional (uses fallback if quota exceeded)

---

## 🎉 You're Ready!

Once both servers are running:
1. Open http://localhost:3000
2. Start chatting with EduGuide AI!
3. Ask questions about university admissions, eligibility, courses, etc.

**Enjoy your EduGuide AI Agent!** 🎓

