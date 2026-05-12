# AI-powered Smart Library Chatbot System
# Quick Setup Guide

## 🚀 FASTEST WAY TO RUN

### STEP 1: Convert Book Data
```bash
python convert_data.py
```

### STEP 2: Start Backend (Terminal 1)
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### STEP 3: Start Frontend (Terminal 2)
```bash
cd frontend
npm install
npm run dev
```

### STEP 4: Open Browser
```
http://localhost:5173
```

---

## 📋 What You Get

✅ AI Chatbot with TF-IDF + Cosine Similarity NLP
✅ Book Search & Recommendations
✅ Library FAQ Support
✅ Online Booking System
✅ Analytics Dashboard
✅ Beautiful Modern UI
✅ Zero Database Configuration

---

## 🎯 Try These Queries in the Chatbot

💡 "Suggest machine learning books"
💡 "Find Python books"
💡 "What are library hours?"
💡 "Show most popular books"
💡 "Deep learning reference books"

---

## 📁 Project Files Generated

backend/
├── app/
│   ├── main.py                    ← FastAPI Server
│   ├── chatbot_engine.py          ← AI Chatbot Core
│   ├── nlp_processor.py           ← NLP Engine
│   └── data_manager.py            ← Data Management
├── dataset/
│   └── books.csv                  ← Your book data (auto-converted)
└── requirements.txt

frontend/
├── src/
│   ├── pages/
│   │   ├── Chatbot.jsx           ← Main chat interface
│   │   └── Dashboard.jsx         ← Analytics dashboard
│   ├── components/
│   │   ├── ChatMessage.jsx       ← Message display
│   │   ├── BookCard.jsx          ← Book display
│   │   └── QuickSuggestions.jsx  ← Quick actions
│   ├── services/
│   │   └── api.js                ← API calls
│   └── styles/
│       └── index.css             ← Tailwind + custom CSS
└── package.json

---

## 🔑 Default Credentials

Student:     rahul.kumar@aids.edu / password123
Admin:       vishal.puranik@aids.edu / admin123

---

## ⚡ API Endpoints

Chat:           POST   /api/chat
Search:         GET    /api/books/search?q=query
Recommend:      POST   /api/recommendations
Books:          GET    /api/books
Bookings:       GET    /api/bookings/{id}
Dashboard:      GET    /api/dashboard/stats

---

## 🎨 UI Features

✨ ChatGPT-style chat interface
✨ Glassmorphism design
✨ Dark mode optimized
✨ Smooth animations
✨ Fully responsive
✨ Real-time updates

---

## 🧠 Chatbot Intelligence

- Understands natural language
- TF-IDF + Cosine Similarity matching
- Context-aware responses
- Book recommendations
- FAQ automation
- Graceful error handling

---

## 📊 Features

1. **Intelligent Search**     - Find books by title, author, keywords
2. **Recommendations**       - AI suggests relevant books
3. **FAQ Support**          - Automatic answers to common questions
4. **Booking System**       - Reserve books online
5. **Dashboard**            - View analytics & statistics
6. **Late Fees**            - Automatic calculation (₹2/day)
7. **Activity Logs**        - Track all user actions

---

## 🛠️ Tech Stack

Backend:  Python FastAPI, Scikit-learn, Pandas
Frontend: React, Vite, Tailwind CSS, Framer Motion
Storage:  JSON files, CSV files (no database!)

---

## 🎓 Library Info

📍 Location: AIDS Department
⏰ Hours: 8:30 AM - 3:30 PM
👤 Coordinator: Dr. Vishal Puranik
💰 Late Fee: ₹2/day
📚 Book Period: 20 days
🔄 Renewal: Once allowed (20 days)

---

## ✅ System Requirements

- Python 3.8+
- Node.js 16+
- 500MB free disk space
- Modern web browser

---

Need help? Read the full README.md file!
