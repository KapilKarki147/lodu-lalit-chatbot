# AIDS Department - Smart Library Chatbot System

A **highly advanced AI-powered chatbot** for the AIDS Department library with intelligent book recommendations, natural language understanding, and beautiful modern UI.

## 🎯 Key Features

✨ **Intelligent AI Chatbot**
- Powered by TF-IDF and Cosine Similarity NLP
- Understands natural language queries
- Provides smart recommendations
- Handles library FAQs automatically
- Smooth typing animations

📚 **Smart Book Management**
- Intelligent search and recommendations
- Book filtering by category
- Availability status tracking
- Detailed book information

💾 **Online Booking System**
- Reserve books online (2-day validity)
- Automatic status tracking
- Mobile-friendly booking interface

📊 **Analytics Dashboard**
- Real-time statistics
- Popular books tracking
- Overdue book monitoring
- Late fee calculations

🎨 **Beautiful Modern UI**
- ChatGPT-style interface
- Glassmorphism design
- Smooth animations with Framer Motion
- Dark mode optimized
- Fully responsive

## 🏗️ Project Structure

```
chai/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI server
│   │   ├── chatbot_engine.py       # Core chatbot logic
│   │   ├── nlp_processor.py        # NLP & TF-IDF engine
│   │   └── data_manager.py         # Data operations
│   ├── dataset/
│   │   ├── books.csv              # Book database
│   │   ├── users.json             # User profiles
│   │   ├── bookings.json          # Book reservations
│   │   ├── issued_books.json      # Issue tracking
│   │   └── activity_logs.json     # User activity
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/             # React components
│   │   ├── pages/                 # Page components
│   │   ├── services/              # API services
│   │   ├── utils/                 # Utilities
│   │   ├── styles/                # CSS & Tailwind
│   │   └── App.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── Library Book title List 2025-26.xlsx  # Your book dataset
├── convert_data.py                       # Data converter
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- pip & npm

### 1. Convert Excel Data to CSV

```bash
python convert_data.py
```

This will convert your Excel file to the backend's CSV format.

### 2. Setup Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

✅ Backend runs on: `http://localhost:8000`

### 3. Setup Frontend

```bash
cd frontend
npm install
npm run dev
```

✅ Frontend runs on: `http://localhost:5173`

### 4. Open in Browser

Visit: `http://localhost:5173`

## 💬 Chatbot Capabilities

### 1. **Book Recommendations**
- "Suggest machine learning books"
- "Python books for beginners"
- "AI and deep learning resources"

### 2. **Book Search**
- "Find Python books"
- "Search books by Andrew Ng"
- "Show AI books"

### 3. **Library FAQs**
- "What are the library hours?"
- "What's the late fee?"
- "How long can I keep a book?"
- "Tell me about renewal policy"

### 4. **Natural Conversation**
- Greetings detection
- Smart responses
- Context-aware suggestions
- Related book recommendations

## 📖 API Documentation

### Chat Endpoints
- `POST /api/chat` - Send message to chatbot
- `GET /api/chat/suggestions` - Get quick action suggestions
- `GET /api/chat/history` - Get conversation history

### Book Endpoints
- `GET /api/books` - Get all books
- `GET /api/books/{id}` - Get book details
- `GET /api/books/search?q=query` - Search books
- `GET /api/books/categories` - Get all categories

### Recommendation Endpoints
- `POST /api/recommendations` - Get AI recommendations

### Booking Endpoints
- `POST /api/bookings` - Create booking
- `GET /api/bookings/{student_id}` - Get student bookings

### Dashboard Endpoints
- `GET /api/dashboard/stats` - Get statistics
- `GET /api/dashboard/popular-books` - Get popular books
- `GET /api/dashboard/overdue-books` - Get overdue books

## 🔐 Default Credentials

**Student Account:**
- Email: `rahul.kumar@aids.edu`
- Password: `password123`

**Admin Account:**
- Email: `vishal.puranik@aids.edu`
- Password: `admin123`

## 📊 System Architecture

```
Frontend (React + Vite)
    ↓ (API Calls)
Backend (FastAPI)
    ├── NLP Processor (TF-IDF + Cosine Similarity)
    ├── Chatbot Engine (Intelligence & Routing)
    └── Data Manager (JSON/CSV Storage)
        ├── books.csv
        ├── users.json
        ├── bookings.json
        └── issued_books.json
```

## 🧠 NLP Features

### Query Classification
- **Greeting**: "Hi", "Hello", "Good morning"
- **FAQ**: "What are hours?", "Late fees?"
- **Recommendation**: "Suggest books", "Recommend Python books"
- **Search**: "Find books", "Search by author"
- **General**: Any other query

### Similarity Matching
- Uses TF-IDF vectorization
- Cosine similarity ranking
- Multi-field matching (title, author, category, keywords)

### Smart Responses
- Context-aware answers
- Book suggestions
- FAQ automation
- Natural language understanding

## 💾 Database Schema

### books.csv
```
id, title, author, category, keywords, availability, shelf_number
```

### users.json
```json
{
  "students": [{ "id", "name", "email", "password", "role", "department" }],
  "admin": [{ "id", "name", "email", "password", "role", "position" }]
}
```

### bookings.json
```json
{
  "bookings": [{
    "id", "student_id", "book_id", "booking_date",
    "booking_valid_until", "status"
  }]
}
```

### issued_books.json
```json
{
  "issued_books": [{
    "id", "student_id", "book_id", "issue_date",
    "return_date", "status", "late_fee"
  }]
}
```

## 🎨 UI Features

- **ChatGPT-style Design**: Modern minimalist interface
- **Glassmorphism**: Frosted glass effect on cards
- **Animations**: Smooth transitions with Framer Motion
- **Dark Mode**: Easy on the eyes
- **Responsive**: Works on mobile, tablet, desktop
- **Real-time Updates**: Instant message delivery
- **Typing Indicators**: Shows bot is thinking

## 🔧 Configuration

### Backend Settings
Edit `backend/app/main.py` for:
- CORS origins
- API port (default: 8000)
- Database paths

### Frontend Settings
Edit `frontend/vite.config.js` for:
- Development port (default: 5173)
- API proxy settings

## 📈 Analytics Tracked

- Most issued books
- Popular categories
- Student engagement
- Overdue statistics
- Late fee collection
- Booking trends

## 🚨 Late Fee Calculation

- Rate: **₹2 per day**
- Return period: **20 days**
- Auto-calculated on book return

## 🎓 Library Rules

- **Operating Hours**: 8:30 AM to 3:30 PM
- **Coordinator**: Dr. Vishal Puranik
- **Books per Issue**: Up to 4 books
- **Renewal**: Allowed once (20 more days)
- **Reservation**: Valid for 2 days

## 🤝 Contributing

This is a portfolio project. Feel free to extend with:
- SMS notifications
- Email alerts
- Advanced analytics
- Mobile app
- Payment integration

## 📝 License

MIT License

## 👨‍💻 Developed For

**AIDS Department**
Artificial Intelligence and Data Science

---

**Made with ❤️ using Python, React, and AI**
