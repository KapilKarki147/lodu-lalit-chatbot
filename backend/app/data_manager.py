"""
Data Manager - Handles all file-based storage operations
Manages JSON and CSV files for the library system
"""

import json
import csv
import os
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime, timedelta

class DataManager:
    """
    Manages all data operations including users, books, bookings, and issued books.
    Uses JSON files for structured data and CSV for books dataset.
    """
    
    def __init__(self):
        """Initialize DataManager with dataset paths"""
        self.dataset_dir = Path(__file__).parent.parent / "dataset"
        self.books_file = self.dataset_dir / "books.csv"
        self.users_file = self.dataset_dir / "users.json"
        self.bookings_file = self.dataset_dir / "bookings.json"
        self.issued_books_file = self.dataset_dir / "issued_books.json"
        self.activity_logs_file = self.dataset_dir / "activity_logs.json"
        
        # Ensure dataset directory exists
        self.dataset_dir.mkdir(parents=True, exist_ok=True)
    
    # ==================== BOOKS OPERATIONS ====================
    
    def get_all_books(self) -> List[Dict[str, Any]]:
        """
        Retrieve all books from CSV file
        Returns: List of book dictionaries with all metadata
        """
        if not self.books_file.exists():
            return []
        
        books = []
        try:
            with open(self.books_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Convert string boolean to actual boolean
                    row['availability'] = row.get('availability', 'Yes').lower() == 'yes'
                    books.append(row)
        except Exception as e:
            print(f"Error reading books file: {e}")
            return []
        
        return books
    
    def get_book_by_id(self, book_id: str) -> Dict[str, Any] | None:
        """Get a specific book by ID"""
        books = self.get_all_books()
        for book in books:
            if book.get('id') == book_id:
                return book
        return None
    
    def search_books(self, query: str) -> List[Dict[str, Any]]:
        """
        Search books by title, author, or keywords
        Returns: List of matching books
        """
        books = self.get_all_books()
        query_lower = query.lower()
        results = []
        
        for book in books:
            title = book.get('title', '').lower()
            author = book.get('author', '').lower()
            category = book.get('category', '').lower()
            keywords = book.get('keywords', '').lower()
            
            if (query_lower in title or 
                query_lower in author or 
                query_lower in category or 
                query_lower in keywords):
                results.append(book)
        
        return results
    
    def get_books_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Get all books in a specific category"""
        books = self.get_all_books()
        return [b for b in books if b.get('category', '').lower() == category.lower()]
    
    # ==================== USERS OPERATIONS ====================
    
    def get_users(self) -> Dict[str, Any]:
        """Retrieve all users from JSON file"""
        if not self.users_file.exists():
            return {"students": [], "admin": []}
        
        try:
            with open(self.users_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading users file: {e}")
            return {"students": [], "admin": []}
    
    def authenticate_user(self, email: str, password: str) -> Dict[str, Any] | None:
        """Authenticate user by email and password"""
        users = self.get_users()
        
        # Check students
        for student in users.get('students', []):
            if student.get('email') == email and student.get('password') == password:
                return student
        
        # Check admin
        for admin in users.get('admin', []):
            if admin.get('email') == email and admin.get('password') == password:
                return admin
        
        return None
    
    def save_users(self, users: Dict[str, Any]) -> bool:
        """Save users data to JSON file"""
        try:
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(users, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving users file: {e}")
            return False
    
    # ==================== BOOKINGS OPERATIONS ====================
    
    def get_bookings(self) -> List[Dict[str, Any]]:
        """Retrieve all bookings"""
        if not self.bookings_file.exists():
            return []
        
        try:
            with open(self.bookings_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('bookings', [])
        except Exception as e:
            print(f"Error reading bookings file: {e}")
            return []
    
    def get_student_bookings(self, student_id: str) -> List[Dict[str, Any]]:
        """Get all bookings for a specific student"""
        bookings = self.get_bookings()
        return [b for b in bookings if b.get('student_id') == student_id]
    
    def create_booking(self, student_id: str, book_id: str) -> Dict[str, Any]:
        """Create a new book booking (valid for 2 days)"""
        bookings = self.get_bookings()
        
        booking_id = f"BK{len(bookings) + 1:03d}"
        booking_date = datetime.now().strftime("%Y-%m-%d")
        booking_valid_until = (datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d")
        
        new_booking = {
            "id": booking_id,
            "student_id": student_id,
            "book_id": book_id,
            "booking_date": booking_date,
            "booking_valid_until": booking_valid_until,
            "status": "pending_pickup",
            "notes": ""
        }
        
        bookings.append(new_booking)
        self._save_bookings(bookings)
        return new_booking
    
    def _save_bookings(self, bookings: List[Dict[str, Any]]) -> bool:
        """Save bookings to JSON file"""
        try:
            with open(self.bookings_file, 'w', encoding='utf-8') as f:
                json.dump({"bookings": bookings}, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving bookings file: {e}")
            return False
    
    # ==================== ISSUED BOOKS OPERATIONS ====================
    
    def get_issued_books(self) -> List[Dict[str, Any]]:
        """Retrieve all issued books"""
        if not self.issued_books_file.exists():
            return []
        
        try:
            with open(self.issued_books_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('issued_books', [])
        except Exception as e:
            print(f"Error reading issued books file: {e}")
            return []
    
    def get_student_issued_books(self, student_id: str) -> List[Dict[str, Any]]:
        """Get all issued books for a specific student"""
        issued = self.get_issued_books()
        return [b for b in issued if b.get('student_id') == student_id]
    
    def issue_book(self, student_id: str, book_id: str) -> Dict[str, Any] | None:
        """Issue a book to a student (20-day return period)"""
        issued = self.get_issued_books()
        
        issue_id = f"IB{len(issued) + 1:03d}"
        issue_date = datetime.now().strftime("%Y-%m-%d")
        return_date = (datetime.now() + timedelta(days=20)).strftime("%Y-%m-%d")
        
        new_issue = {
            "id": issue_id,
            "student_id": student_id,
            "book_id": book_id,
            "issue_date": issue_date,
            "return_date": return_date,
            "actual_return_date": None,
            "status": "issued",
            "late_fee": 0
        }
        
        issued.append(new_issue)
        self._save_issued_books(issued)
        return new_issue
    
    def return_book(self, issue_id: str) -> Dict[str, Any] | None:
        """Return an issued book and calculate late fees (₹2/day)"""
        issued = self.get_issued_books()
        
        for book_issue in issued:
            if book_issue.get('id') == issue_id:
                actual_return = datetime.now().strftime("%Y-%m-%d")
                book_issue['actual_return_date'] = actual_return
                
                # Calculate late fees
                return_date = datetime.strptime(book_issue['return_date'], "%Y-%m-%d")
                actual_return_date = datetime.strptime(actual_return, "%Y-%m-%d")
                
                if actual_return_date > return_date:
                    days_late = (actual_return_date - return_date).days
                    book_issue['late_fee'] = days_late * 2  # ₹2 per day
                
                book_issue['status'] = 'returned'
                self._save_issued_books(issued)
                return book_issue
        
        return None
    
    def _save_issued_books(self, issued: List[Dict[str, Any]]) -> bool:
        """Save issued books to JSON file"""
        try:
            with open(self.issued_books_file, 'w', encoding='utf-8') as f:
                json.dump({"issued_books": issued}, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving issued books file: {e}")
            return False
    
    # ==================== ACTIVITY LOGS ====================
    
    def log_activity(self, user_id: str, action: str, details: str = "") -> bool:
        """Log user activity for analytics"""
        try:
            logs = []
            if self.activity_logs_file.exists():
                with open(self.activity_logs_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    logs = data.get('logs', [])
            
            log_id = f"L{len(logs) + 1:04d}"
            log_entry = {
                "id": log_id,
                "timestamp": datetime.now().isoformat(),
                "user_id": user_id,
                "action": action,
                "details": details
            }
            
            logs.append(log_entry)
            
            with open(self.activity_logs_file, 'w', encoding='utf-8') as f:
                json.dump({"logs": logs}, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error logging activity: {e}")
            return False
    
    # ==================== ANALYTICS ====================
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get dashboard statistics"""
        books = self.get_all_books()
        issued = self.get_issued_books()
        bookings = self.get_bookings()
        users = self.get_users()
        
        # Calculate stats
        total_books = len(books)
        available_books = sum(1 for b in books if b.get('availability'))
        total_issued = len([i for i in issued if i.get('status') == 'issued'])
        total_students = len(users.get('students', []))
        
        # Most issued books
        book_counts = {}
        for issue in issued:
            book_id = issue.get('book_id')
            book_counts[book_id] = book_counts.get(book_id, 0) + 1
        
        most_issued = sorted(book_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # Category distribution
        categories = {}
        for book in books:
            cat = book.get('category', 'Unknown')
            categories[cat] = categories.get(cat, 0) + 1
        
        # Overdue books
        overdue_count = 0
        today = datetime.now()
        for issue in issued:
            if issue.get('status') == 'issued':
                return_date = datetime.strptime(issue.get('return_date'), "%Y-%m-%d")
                if today > return_date:
                    overdue_count += 1
        
        return {
            "total_books": total_books,
            "available_books": available_books,
            "issued_books": total_issued,
            "total_students": total_students,
            "total_bookings": len(bookings),
            "overdue_books": overdue_count,
            "category_distribution": categories,
            "most_issued_books": most_issued
        }
