# System Architecture Guide

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER BROWSER                                │
│                   (React Frontend)                              │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  • Chat Interface (Chatbot.jsx)                           │  │
│  │  • Dashboard (Dashboard.jsx)                              │  │
│  │  • Book Cards, Messages, Animations                       │  │
│  │  • Tailwind CSS + Framer Motion                           │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                           ↓ HTTP/REST
┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND SERVER                               │
│              (Python FastAPI @ localhost:8000)                  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                   main.py (FastAPI)                       │  │
│  │  • HTTP Route Handlers                                    │  │
│  │  • CORS Configuration                                     │  │
│  │  • Request/Response Management                            │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              chatbot_engine.py                            │  │
│  │  • Message Processing                                     │  │
│  │  • Query Routing                                          │  │
│  │  • Response Generation                                    │  │
│  │  • Conversation Management                                │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              nlp_processor.py                             │  │
│  │  • TF-IDF Vectorization                                   │  │
│  │  • Cosine Similarity Ranking                              │  │
│  │  • Query Classification                                   │  │
│  │  • Intent Detection                                       │  │
│  │  • FAQ Matching                                           │  │
│  └───────────────────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │              data_manager.py                              │  │
│  │  • File I/O Operations                                    │  │
│  │  • JSON/CSV Handling                                      │  │
│  │  • Data Persistence                                       │  │
│  │  • Query Execution                                        │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                           ↓ File System
┌─────────────────────────────────────────────────────────────────┐
│                    LOCAL FILE STORAGE                           │
│              (backend/dataset directory)                        │
│  ┌──────────────────┐  ┌────────────────┐  ┌──────────────────┐│
│  │   books.csv      │  │   users.json   │  │ bookings.json    ││
│  │                  │  │                │  │                  ││
│  │ • Title          │  │ • Students     │  │ • Reservations   ││
│  │ • Author         │  │ • Admin Users  │  │ • Status         ││
│  │ • Category       │  │ • Credentials  │  │ • Dates          ││
│  │ • Keywords       │  │                │  │                  ││
│  │ • Availability   │  │                │  │                  ││
│  │ • Shelf Number   │  │                │  │                  ││
│  └──────────────────┘  └────────────────┘  └──────────────────┘│
│  ┌────────────────────┐  ┌──────────────────────────────────────┐│
│  │ issued_books.json  │  │  activity_logs.json                  ││
│  │                    │  │                                      ││
│  │ • Issue Records    │  │ • User Actions                       ││
│  │ • Return Tracking  │  │ • Search Queries                     ││
│  │ • Late Fees        │  │ • Timestamps                         ││
│  │ • Dates            │  │                                      ││
│  └────────────────────┘  └──────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
USER TYPES QUERY
        ↓
┌─────────────────────────────────────────┐
│    FRONTEND (Chatbot.jsx)               │
│  • Captures user input                  │
│  • Shows loading state                  │
│  • Displays response                    │
└─────────────────────────────────────────┘
        ↓ POST /api/chat
┌─────────────────────────────────────────┐
│    BACKEND (main.py)                    │
│  • Receives message                     │
│  • Calls ChatbotEngine                  │
│  • Logs activity                        │
└─────────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────┐
│    CHATBOT ENGINE (chatbot_engine.py)   │
│  • Routes query type                    │
│  • Calls appropriate handler            │
│  • Manages conversation                 │
└─────────────────────────────────────────┘
        ↓
        ├─→ Greeting Handler
        │
        ├─→ FAQ Handler
        │       ↓
        │   NLP: Keyword Matching
        │       ↓
        │   Return Answer
        │
        ├─→ Recommendation Handler
        │       ↓
        │   DataManager: Get Books
        │       ↓
        │   NLP: TF-IDF Ranking
        │       ↓
        │   Return Top 5 Books
        │
        └─→ Search Handler
                ↓
            DataManager: Query Books
                ↓
            NLP: Rank Results
                ↓
            Return Matches
                ↓
        ┌─────────────────────────────────┐
        │    FRONTEND                     │
        │  • Displays books               │
        │  • Shows buttons                │
        │  • Enables interactions         │
        └─────────────────────────────────┘
```

## Component Communication

### Frontend Components

```
App.jsx
├── Chatbot.jsx (Main Page)
│   ├── ChatMessage.jsx (Displays each message)
│   │   └── BookCard.jsx (Shows book preview)
│   ├── QuickSuggestions.jsx (Quick action buttons)
│   └── API Calls (services/api.js)
│
└── Dashboard.jsx (Analytics Page)
    └── API Calls (services/api.js)
```

### Backend Components

```
main.py (FastAPI App)
├── Route: POST /api/chat
│   └── ChatbotEngine.process_message()
│
├── Route: GET /api/books
│   └── DataManager.get_all_books()
│
├── Route: POST /api/recommendations
│   ├── DataManager.get_all_books()
│   ├── NLPProcessor.rank_books_by_similarity()
│   └── Return results
│
└── Route: GET /api/dashboard/stats
    └── DataManager.get_statistics()
```

## NLP Processing Pipeline

```
USER QUERY
    ↓
┌─────────────────────────────────────────┐
│     QUERY CLASSIFICATION                │
│  nlp.classify_query(query)              │
│  Returns: greeting|faq|recommendation|  │
│           search|general                │
└─────────────────────────────────────────┘
    ↓
    ├─ GREETING
    │  → Match with greeting dict
    │  → Return predefined response
    │
    ├─ FAQ
    │  → Extract keywords
    │  → Match with FAQ database
    │  → Return answer
    │
    ├─ RECOMMENDATION
    │  → Extract category preference
    │  → Get all books from CSV
    │  → TF-IDF vectorization
    │  → Cosine similarity ranking
    │  → Return top 5
    │
    ├─ SEARCH
    │  → Extract search terms
    │  → TF-IDF ranking
    │  → Return matches
    │
    └─ GENERAL
       → Try book matching
       → Return suggestions

    ↓
GENERATE RESPONSE
    ↓
RETURN TO FRONTEND
```

## Database Schema Relationships

```
┌─────────────┐
│  books.csv  │
├─────────────┤
│ id (PK)     │────┐
│ title       │    │
│ author      │    │
│ category    │    │
│ keywords    │    │
└─────────────┘    │
                   │
    ┌──────────────┼──────────────┬──────────────┐
    │              │              │              │
┌────────────┐ ┌──────────────┐ ┌──────────────┐
│bookings    │ │issued_books  │ │activity_logs │
├────────────┤ ├──────────────┤ ├──────────────┤
│id (PK)     │ │id (PK)       │ │id (PK)       │
│student_id  │ │student_id    │ │user_id       │
│book_id (FK)│ │book_id (FK)  │ │action        │
│status      │ │status        │ │timestamp     │
│dates       │ │late_fee      │ │details       │
└────────────┘ └──────────────┘ └──────────────┘
    │
    └─────────────────────┬─────────────────────┐
                          │                     │
                    ┌──────────┐        ┌──────────┐
                    │users.json│        │activity  │
                    ├──────────┤        │already   │
                    │students  │        │tracked   │
                    │admin     │        └──────────┘
                    │(auth)    │
                    └──────────┘
```

## Request-Response Flow Example

### User Asks: "Suggest machine learning books"

```
1. FRONTEND
   POST /api/chat
   {
     "message": "Suggest machine learning books",
     "user_id": "user_guest"
   }

2. BACKEND (main.py)
   @app.post("/api/chat")
   async def chat(message_data: ChatMessage):
     response = chatbot.process_message(...)

3. CHATBOT ENGINE
   query_type = nlp.classify_query(query)
   → Returns: "recommendation"
   
   response, suggestions = _handle_recommendation_query(query)

4. NLP PROCESSOR
   nlp.rank_books_by_similarity(query, books)
   → TF-IDF vectorization
   → Cosine similarity calculation
   → Return sorted by relevance

5. RESPONSE
   {
     "message": "🎯 Here are my recommendations...",
     "suggestions": [...],
     "query_type": "recommendation",
     "has_books": true,
     "books": [
       {
         "id": "B0001",
         "title": "Machine Learning Basics",
         "author": "Andrew Ng",
         ...
       },
       ...
     ]
   }

6. FRONTEND
   • Displays message
   • Shows book cards
   • Enables reserve buttons
   • Auto-scrolls to bottom
   • Shows animations
```

## Technology Integration Points

### Frontend ↔ Backend
- **API Client**: axios (frontend/src/services/api.js)
- **Protocol**: HTTP/REST JSON
- **CORS**: Enabled for localhost development

### Backend ↔ Storage
- **CSV**: pandas library (books.csv)
- **JSON**: Python json module (users, bookings, etc.)
- **Paths**: Relative to backend/dataset/

### NLP ↔ Data
- **Vectorization**: scikit-learn TfidfVectorizer
- **Similarity**: sklearn.metrics.pairwise.cosine_similarity
- **Text Processing**: Python regex & natural language

## Performance Optimizations

1. **In-Memory Caching**: Books loaded once at startup
2. **Efficient Similarity**: Only computed when needed
3. **Lazy Loading**: Frontend loads data on demand
4. **Pagination**: Books paginated in API responses
5. **Compression**: Gzipped JSON responses

## Security Considerations

1. **CORS**: Configured for localhost only
2. **Input Validation**: All inputs validated
3. **No SQL Injection**: JSON/CSV used, not databases
4. **No Authentication Bypass**: Simple token system
5. **Data Privacy**: All data local, no external APIs
