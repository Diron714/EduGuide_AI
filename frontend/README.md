# EduGuide AI Agent - Frontend

React frontend for the EduGuide AI Agent system with Apple-inspired design.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Environment

Create a `.env` file:

```env
REACT_APP_API_URL=http://localhost:8000/api
```

### 3. Start Development Server

```bash
npm start
```

The app will open at http://localhost:3000

## 📁 Project Structure

```
frontend/
├── public/
│   └── index.html          # HTML entry point
├── src/
│   ├── components/         # React components
│   │   ├── Header.jsx
│   │   ├── ChatContainer.jsx
│   │   ├── MessageBubble.jsx
│   │   ├── InputBar.jsx
│   │   ├── TypingIndicator.jsx
│   │   └── WelcomeScreen.jsx
│   ├── hooks/
│   │   └── useChat.js      # Custom chat hook
│   ├── services/
│   │   └── api.js          # API communication
│   ├── styles/
│   │   ├── variables.css   # CSS variables
│   │   ├── components.css  # Component styles
│   │   └── animations.css # Animations
│   ├── App.js              # Main app component
│   ├── App.css             # App styles
│   └── index.js            # React entry point
└── package.json
```

## 🎨 Design Features

- **Apple-Inspired UI**: Clean, minimal, premium design
- **Responsive**: Works on mobile and desktop
- **Smooth Animations**: Micro-interactions and transitions
- **Accessibility**: Screen-reader friendly
- **Modern Typography**: SF Pro-inspired fonts

## 🔧 Configuration

### Backend URL

Update `REACT_APP_API_URL` in `.env` to point to your backend:

```env
REACT_APP_API_URL=http://localhost:8000/api
```

## 📱 Features

- ✅ Chat interface with message bubbles
- ✅ Typing indicator animation
- ✅ Welcome screen with quick actions
- ✅ Real-time message display
- ✅ Auto-scroll to latest message
- ✅ Error handling
- ✅ Loading states
- ✅ Responsive design

## 🏗️ Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build/` folder.

## 📝 Notes

- Make sure the backend is running on the configured port
- CORS is configured in the backend for localhost:3000
- The app automatically connects to the backend API

