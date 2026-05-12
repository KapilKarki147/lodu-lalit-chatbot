"""
FastAPI Main Application - AIDS Department Smart Library Chatbot
Provides RESTful API endpoints for the chatbot system
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import pandas as pd
from pathlib import Path
import json
import os

from .chatbot_engine import ChatbotEngine
from .data_manager import DataManager
from .nlp_processor import NLPProcessor

# Initialize FastAPI app
app = FastAPI(
    title="AIDS Department Library Chatbot",
    description="AI-powered smart library chatbot system",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
chatbot = ChatbotEngine()
data_manager = DataManager()
nlp = NLPProcessor()

# ==================== Pydantic Models ====================

class ChatMessage(BaseModel):
    """Chat message request"""
    message: str
    user_id: Optional[str] = None

class BookRecommendation(BaseModel):
    """Book recommendation request"""
    query: str
    category: Optional[str] = None
    limit: int = 5

class BookingRequest(BaseModel):
    """Book booking request"""
    student_id: str
    book_id: str

class UserLogin(BaseModel):
    """User login request"""
    email: str
    password: str

class BookReturn(BaseModel):
    """Book return request"""
    issue_id: str

# ==================== Health Check ====================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "AIDS Library Chatbot"}

# ==================== CHATBOT ENDPOINTS ====================

@app.post("/api/chat")
async def chat(message_data: ChatMessage):
    """
    Main chatbot endpoint - Process user message and get AI response
    
    - **message**: User's query or message
    - **user_id**: Optional user identifier for personalization
    """
    try:
        print(f"🔵 Chat request received: {message_data.message}")
        if not message_data.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        print(f"🟡 Processing message...")
        response = chatbot.process_message(
            message_data.message,
            user_id=message_data.user_id
        )
        print(f"🟢 Response generated: {response.get('query_type')}")
        
        return response
    except Exception as e:
        print(f"🔴 Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/chat/suggestions")
async def get_suggestions():
    """Get quick action suggestions"""
    return {"suggestions": chatbot.get_quick_suggestions()}

@app.get("/api/chat/history")
async def get_conversation_history():
    """Get conversation history"""
    return {"history": chatbot.get_conversation_history()}

@app.post("/api/chat/clear")
async def clear_history():
    """Clear conversation history"""
    chatbot.clear_conversation_history()
    return {"message": "Conversation history cleared"}

# ==================== BOOK ENDPOINTS ====================

@app.get("/api/books")
async def get_all_books(skip: int = 0, limit: int = 50):
    """Get all books with pagination"""
    books = data_manager.get_all_books()
    return {
        "total": len(books),
        "books": books[skip:skip + limit]
    }

@app.get("/api/books/{book_id}")
async def get_book(book_id: str):
    """Get detailed information about a specific book"""
    book = chatbot.get_book_details(book_id)
    
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Get similar books
    similar = chatbot.get_similar_books(book_id, limit=4)
    
    return {
        "book": book,
        "similar_books": similar
    }

@app.get("/api/books/search")
async def search_books(q: str = Query(..., min_length=1)):
    """Search books by title, author, or keywords"""
    if not q.strip():
        raise HTTPException(status_code=400, detail="Search query cannot be empty")
    
    results = data_manager.search_books(q)
    
    return {
        "query": q,
        "total": len(results),
        "results": results
    }

@app.get("/api/books/category/{category}")
async def get_books_by_category(category: str):
    """Get all books in a specific category"""
    books = data_manager.get_books_by_category(category)
    
    return {
        "category": category,
        "total": len(books),
        "books": books
    }

@app.get("/api/books/categories")
async def get_categories():
    """Get all available book categories"""
    books = data_manager.get_all_books()
    categories = list(set(b.get('category', 'Unknown') for b in books))
    
    return {
        "total": len(categories),
        "categories": sorted(categories)
    }

# ==================== RECOMMENDATION ENDPOINTS ====================

@app.post("/api/recommendations")
async def get_recommendations(rec_data: BookRecommendation):
    """Get AI-powered book recommendations"""
    if not rec_data.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    books = data_manager.get_all_books()
    
    # Filter by category if provided
    if rec_data.category:
        books = [b for b in books if rec_data.category.lower() in b.get('category', '').lower()]
    
    # Rank by similarity
    ranked = chatbot.nlp.rank_books_by_similarity(rec_data.query, books)
    
    recommendations = [
        {
            "book": book,
            "score": float(score)
        }
        for book, score in ranked[:rec_data.limit]
    ]
    
    return {
        "query": rec_data.query,
        "total": len(recommendations),
        "recommendations": recommendations
    }

# ==================== BOOKING ENDPOINTS ====================

@app.post("/api/bookings")
async def create_booking(booking_data: BookingRequest):
    """Create a new book booking"""
    try:
        # Verify book exists
        book = data_manager.get_book_by_id(booking_data.book_id)
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        
        # Create booking
        booking = data_manager.create_booking(
            booking_data.student_id,
            booking_data.book_id
        )
        
        return {
            "success": True,
            "booking": booking,
            "message": "Book reserved successfully! Valid for 2 days."
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/bookings/{student_id}")
async def get_student_bookings(student_id: str):
    """Get all bookings for a student"""
    bookings = data_manager.get_student_bookings(student_id)
    
    # Enhance with book details
    enhanced_bookings = []
    for booking in bookings:
        book = data_manager.get_book_by_id(booking.get('book_id'))
        enhanced_bookings.append({
            "booking": booking,
            "book": book
        })
    
    return {
        "student_id": student_id,
        "total": len(enhanced_bookings),
        "bookings": enhanced_bookings
    }

@app.get("/api/bookings/pending/{student_id}")
async def get_pending_bookings(student_id: str):
    """Get pending bookings for a student"""
    bookings = data_manager.get_student_bookings(student_id)
    pending = [b for b in bookings if b.get('status') == 'pending_pickup']
    
    return {
        "student_id": student_id,
        "total": len(pending),
        "pending": pending
    }

# ==================== ISSUED BOOKS ENDPOINTS ====================

@app.get("/api/issued-books/{student_id}")
async def get_student_issued_books(student_id: str):
    """Get all issued books for a student"""
    issued = data_manager.get_student_issued_books(student_id)
    
    # Enhance with book details and calculate overdue status
    from datetime import datetime
    enhanced_issued = []
    
    for issue in issued:
        book = data_manager.get_book_by_id(issue.get('book_id'))
        
        is_overdue = False
        days_overdue = 0
        if issue.get('status') == 'issued':
            return_date = datetime.strptime(issue.get('return_date'), "%Y-%m-%d")
            if datetime.now() > return_date:
                is_overdue = True
                days_overdue = (datetime.now() - return_date).days
        
        enhanced_issued.append({
            "issue": issue,
            "book": book,
            "is_overdue": is_overdue,
            "days_overdue": days_overdue
        })
    
    return {
        "student_id": student_id,
        "total": len(enhanced_issued),
        "issued_books": enhanced_issued
    }

@app.post("/api/issued-books/return")
async def return_book(return_data: BookReturn):
    """Return an issued book and calculate late fees"""
    try:
        result = data_manager.return_book(return_data.issue_id)
        
        if not result:
            raise HTTPException(status_code=404, detail="Issue not found")
        
        return {
            "success": True,
            "message": "Book returned successfully",
            "issue": result,
            "late_fee": result.get('late_fee')
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# ==================== AUTHENTICATION ENDPOINTS ====================

@app.post("/api/auth/login")
async def login(login_data: UserLogin):
    """User login endpoint"""
    user = data_manager.authenticate_user(login_data.email, login_data.password)
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {
        "success": True,
        "user": user,
        "token": f"token_{user.get('id')}"  # Simple token generation
    }

@app.get("/api/auth/user/{user_id}")
async def get_user(user_id: str):
    """Get user information"""
    users = data_manager.get_users()
    
    # Search in students
    for student in users.get('students', []):
        if student.get('id') == user_id:
            return student
    
    # Search in admin
    for admin in users.get('admin', []):
        if admin.get('id') == user_id:
            return admin
    
    raise HTTPException(status_code=404, detail="User not found")

# ==================== DASHBOARD ENDPOINTS ====================

@app.get("/api/dashboard/stats")
async def get_dashboard_stats():
    """Get dashboard statistics"""
    stats = data_manager.get_statistics()
    return stats

@app.get("/api/dashboard/popular-books")
async def get_popular_books(limit: int = 10):
    """Get most issued/popular books"""
    issued = data_manager.get_issued_books()
    
    # Count book issues
    book_counts = {}
    for issue in issued:
        book_id = issue.get('book_id')
        book_counts[book_id] = book_counts.get(book_id, 0) + 1
    
    # Get book details for top books
    popular = []
    for book_id, count in sorted(book_counts.items(), key=lambda x: x[1], reverse=True)[:limit]:
        book = data_manager.get_book_by_id(book_id)
        if book:
            popular.append({
                "book": book,
                "issue_count": count
            })
    
    return {
        "total": len(popular),
        "popular_books": popular
    }

@app.get("/api/dashboard/overdue-books")
async def get_overdue_books():
    """Get list of overdue books"""
    from datetime import datetime
    
    issued = data_manager.get_issued_books()
    overdue_list = []
    
    for issue in issued:
        if issue.get('status') == 'issued':
            return_date = datetime.strptime(issue.get('return_date'), "%Y-%m-%d")
            if datetime.now() > return_date:
                book = data_manager.get_book_by_id(issue.get('book_id'))
                days_late = (datetime.now() - return_date).days
                late_fee = days_late * 2
                
                overdue_list.append({
                    "issue": issue,
                    "book": book,
                    "days_overdue": days_late,
                    "late_fee": late_fee
                })
    
    return {
        "total": len(overdue_list),
        "overdue_books": sorted(overdue_list, key=lambda x: x['days_overdue'], reverse=True)
    }

# ==================== STATIC DATA LOADING ====================

@app.on_event("startup")
async def load_book_data():
    """Load book data from Excel file on startup"""
    try:
        excel_file = Path(__file__).parent.parent.parent / "Library Book title List 2025-26 .xlsx"
        
        if excel_file.exists():
            # Read Excel file with correct header row (row 7 = index 6)
            df = pd.read_excel(excel_file, sheet_name=0, header=6)
            
            # Skip the first row which contains column names as data
            df = df.iloc[1:].reset_index(drop=True)
            
            # Map columns from Excel to our schema
            # Excel columns: Sr.No, Title of the Book, Author, Publication, Students Name, Class
            df.columns = ['sr_no', 'title', 'author', 'category', 'student_name', 'class']
            
            # Clean up data
            df['title'] = df['title'].fillna('Unknown').astype(str).str.strip()
            df['author'] = df['author'].fillna('Unknown').astype(str).str.strip()
            df['category'] = df['category'].fillna('General').astype(str).str.strip()
            
            # Extract keywords from title and category
            df['keywords'] = df['title'].str.lower() + ', ' + df['category'].str.lower()
            
            # Add default columns
            df['availability'] = 'Yes'
            df['shelf_number'] = 'A-' + df['sr_no'].astype(str).str.zfill(3)
            
            # Add ID column
            df['id'] = [f"B{i+1:04d}" for i in range(len(df))]
            
            # Select only required columns
            df = df[['id', 'title', 'author', 'category', 'keywords', 'availability', 'shelf_number']]
            
            # Remove any empty rows
            df = df[df['title'] != 'Unknown']
            
            # Save to CSV
            csv_file = data_manager.books_file
            df.to_csv(csv_file, index=False, encoding='utf-8')
            print(f"✅ Loaded {len(df)} books from Excel file")
        else:
            print("⚠️ Excel file not found, using empty database")
    except Exception as e:
        print(f"❌ Error loading book data: {e}")

# ==================== ERROR HANDLERS ====================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    return {
        "error": True,
        "status_code": exc.status_code,
        "detail": exc.detail
    }

# ==================== ROOT ENDPOINT ====================

@app.get("/")
async def root():
    """Root endpoint with API info"""
    return {
        "name": "AIDS Department Smart Library Chatbot",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "chat": "/api/chat",
            "books": "/api/books",
            "recommendations": "/api/recommendations",
            "bookings": "/api/bookings",
            "dashboard": "/api/dashboard/stats"
        }
    }

# ==================== Health Check ====================

@app.get("/health")
async def health_check():
    """Health check endpoint for deployment monitoring"""
    return {"status": "healthy", "service": "AIDS Library Chatbot API"}

# ==================== Static Files Serving ====================

# Mount static files for React frontend (for production deployment)
static_dir = Path(__file__).parent.parent.parent / "static"
if static_dir.exists():
    app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
