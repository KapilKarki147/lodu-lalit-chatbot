"""
NLP Processor - Advanced Natural Language Processing for the Chatbot
Uses TF-IDF and Cosine Similarity for intelligent text understanding
"""

import re
from typing import List, Dict, Tuple, Any
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class NLPProcessor:
    """
    Processes natural language queries using TF-IDF and Cosine Similarity.
    Enables intelligent book recommendations and FAQ matching.
    """
    
    def __init__(self):
        """Initialize NLP processor with common patterns"""
        self.vectorizer = TfidfVectorizer(lowercase=True, stop_words='english')
        
        # Library FAQs database - Updated with real library info
        self.faqs = {
            "hours": {
                "keywords": ["hours", "timing", "time", "open", "close", "when", "timings"],
                "answer": "📚 **Library Timings:**\nThe AIDS Department Library is open from **8:30 AM to 3:30 PM** on weekdays. We're closed on weekends and holidays. Feel free to visit us during these hours!"
            },
            "coordinator": {
                "keywords": ["coordinator", "librarian", "staff", "manager", "contact", "who", "incharge"],
                "answer": "👨‍💼 **Library Coordinator:**\nThe Library Coordinator is **Dr. Vishal Puranik**. You can reach out to them for any library-related queries or assistance."
            },
            "support_contact": {
                "keywords": ["support", "contact", "email", "reach", "help", "assistance", "kapil"],
                "answer": "📧 **Student Support Contact:**\nYou can reach our library support team at: **kapil.karki@dypic.in**\nFeel free to send any queries or report issues!"
            },
            "late_fee": {
                "keywords": ["late fee", "penalty", "fine", "charge", "overdue", "rupees", "₹"],
                "answer": "💰 **Late Fee Policy:**\nLate fees are **₹2 per day** after the return date. Return your books on time to avoid charges!"
            },
            "return_period": {
                "keywords": ["return", "due date", "period", "keep", "days", "how long", "20 days"],
                "answer": "📅 **Book Return Policy:**\nBooks must be returned within **20 days** from the issue date. This ensures other students get access to the books too!"
            },
            "reservation": {
                "keywords": ["reserve", "reservation", "booking", "hold", "book a book"],
                "answer": "🔖 **Booking Policy:**\nYou can reserve a book online through our system. **Online booking is valid for 2 days only.** If you don't collect the book physically within 2 days, the booking expires automatically."
            },
            "lost_book": {
                "keywords": ["lost", "missing", "damaged", "broken", "damage", "loss"],
                "answer": "⚠️ **Lost Book Policy:**\nIf you lose or damage a book, please **inform the library coordinator immediately**. You may need to replace the book or follow the department's replacement rules."
            },
            "book_limit": {
                "keywords": ["limit", "maximum", "how many", "issue", "borrow"],
                "answer": "📖 **Book Issuance Limit:**\nStudents can issue up to **4 books** at a time. Once you return a book, you can issue another one. This helps ensure fair access for all students!"
            },
            "reference_books": {
                "keywords": ["reference", "reference book", "read inside"],
                "answer": "🏷️ **Reference Book Policy:**\nReference books are **only available inside the library** and cannot be issued. You must read them within the library premises."
            }
        }
        
        # Common greetings
        self.greetings = {
            "hello": "👋 Hello! Welcome to AIDS Department Library. How can I help you today?",
            "hi": "👋 Hi there! I'm your AI library assistant. What can I help you with?",
            "hey": "👋 Hey! Great to see you. Need help finding books or information about our library?",
            "good morning": "☀️ Good morning! Ready to explore our library? What are you looking for?",
            "good afternoon": "🌤️ Good afternoon! How can I assist you with your library needs?",
            "good evening": "🌙 Good evening! What can I help you find today?",
            "thanks": "😊 You're welcome! Feel free to ask me anything about our library.",
            "thank you": "😊 Happy to help! Don't hesitate to reach out if you need more information.",
            "bye": "👋 Goodbye! Have a great day and happy reading!",
            "goodbye": "👋 Goodbye! Feel free to come back anytime you need library assistance."
        }
        
        # Recommendation keywords
        self.recommendation_keywords = {
            "machine learning": "machine learning, ml, algorithms, deep learning",
            "python": "python, programming, code",
            "data science": "data science, analytics, data analysis",
            "artificial intelligence": "artificial intelligence, ai, neural networks",
            "interview": "interview, preparation, questions, competitive, exam",
            "beginner": "beginner, beginner-friendly, introduction, basics",
            "advanced": "advanced, expert, professional"
        }
    
    def classify_query(self, query: str) -> str:
        """
        Classify the type of query to determine response strategy
        
        Returns: 'greeting', 'faq', 'recommendation', 'search', or 'general'
        """
        query_lower = query.lower().strip()
        
        # Check for greetings
        for greeting_word in self.greetings.keys():
            if greeting_word in query_lower:
                return "greeting"
        
        # Check for FAQ keywords
        for faq_type, faq_data in self.faqs.items():
            for keyword in faq_data["keywords"]:
                if keyword in query_lower:
                    return "faq"
        
        # Check for recommendation keywords
        rec_keywords = " ".join(self.recommendation_keywords.values()).lower()
        if any(word in query_lower for word in ["suggest", "recommend", "best", "find me", "looking for"]):
            return "recommendation"
        
        # Check for search keywords
        if any(word in query_lower for word in ["search", "find", "show", "list", "books by", "books about"]):
            return "search"
        
        return "general"
    
    def get_greeting_response(self, query: str) -> str:
        """Generate response for greeting queries"""
        query_lower = query.lower().strip()
        
        for greeting_word, response in self.greetings.items():
            if greeting_word in query_lower:
                return response
        
        return "👋 Hello! I'm here to help. What can I do for you?"
    
    def get_faq_response(self, query: str) -> str | None:
        """Get FAQ response based on query"""
        query_lower = query.lower()
        
        best_match = None
        max_matches = 0
        
        for faq_type, faq_data in self.faqs.items():
            matches = sum(1 for keyword in faq_data["keywords"] if keyword in query_lower)
            if matches > max_matches:
                max_matches = matches
                best_match = faq_data["answer"]
        
        return best_match
    
    def extract_search_terms(self, query: str) -> List[str]:
        """Extract important keywords from search query"""
        # Remove common stopwords manually
        stopwords = {
            "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
            "of", "is", "are", "was", "were", "be", "have", "has", "had", "do",
            "does", "did", "will", "would", "could", "should", "may", "might",
            "must", "can", "i", "you", "he", "she", "it", "we", "they", "this",
            "that", "these", "those", "me", "him", "her", "us", "them"
        }
        
        query_lower = query.lower()
        # Remove special characters
        query_clean = re.sub(r'[^\w\s]', ' ', query_lower)
        words = query_clean.split()
        
        # Filter stopwords and return remaining words
        return [w for w in words if w and w not in stopwords and len(w) > 2]
    
    def calculate_similarity(self, query: str, documents: List[str]) -> np.ndarray:
        """
        Calculate TF-IDF cosine similarity between query and documents
        
        Returns: Array of similarity scores [0, 1] for each document
        """
        if not documents:
            return np.array([])
        
        try:
            # Combine query with documents for vectorization
            all_texts = [query] + documents
            
            # Create TF-IDF vectors
            tfidf_vectors = self.vectorizer.fit_transform(all_texts)
            
            # Calculate cosine similarity between query (first vector) and all documents
            similarities = cosine_similarity(tfidf_vectors[0:1], tfidf_vectors[1:])[0]
            
            return similarities
        except Exception as e:
            print(f"Error calculating similarity: {e}")
            return np.zeros(len(documents))
    
    def rank_books_by_similarity(self, query: str, books: List[Dict[str, Any]]) -> List[Tuple[Dict, float]]:
        """
        Rank books by relevance to query using cosine similarity
        
        Returns: List of (book, similarity_score) tuples, sorted by relevance
        """
        if not books:
            return []
        
        # Create document texts from book metadata
        documents = []
        for book in books:
            # Combine title, author, category, and keywords for better matching
            text = f"{book.get('title', '')} {book.get('author', '')} {book.get('category', '')} {book.get('keywords', '')}"
            documents.append(text)
        
        # Calculate similarities
        similarities = self.calculate_similarity(query, documents)
        
        # Pair books with scores and sort
        ranked = [(books[i], float(similarities[i])) for i in range(len(books))]
        ranked.sort(key=lambda x: x[1], reverse=True)
        
        return ranked
    
    def is_asking_for_recommendations(self, query: str) -> bool:
        """Check if query is asking for recommendations"""
        rec_phrases = ["suggest", "recommend", "best", "what should", "give me", "want", "looking for", "find me"]
        query_lower = query.lower()
        return any(phrase in query_lower for phrase in rec_phrases)
    
    def extract_category_preference(self, query: str) -> str | None:
        """Extract category preference from query"""
        query_lower = query.lower()
        
        categories = ["machine learning", "python", "data science", "artificial intelligence", "interview preparation"]
        
        for category in categories:
            if category in query_lower:
                return category
        
        return None
    
    def generate_smart_response(self, query: str, recommendations: List[Dict] = None) -> str:
        """Generate contextual smart response"""
        query_lower = query.lower()
        
        if recommendations:
            if len(recommendations) == 0:
                return "😕 Sorry, I couldn't find any books matching your query. Try different keywords or browse our categories!"
            elif len(recommendations) == 1:
                book = recommendations[0]
                return f"✨ I found this perfect match for you:\n\n📖 **{book.get('title')}** by {book.get('author')}\n\nCategory: {book.get('category')}\n\nWould you like more recommendations or details about this book?"
            else:
                count = len(recommendations)
                return f"🎯 Found {count} great books for you! Here are my top recommendations based on your interests. You can reserve any of these books!"
        
        return "Let me help you find what you're looking for. Could you provide more details?"
    
    def calculate_query_quality(self, query: str) -> Dict[str, Any]:
        """Analyze query quality and intent"""
        words = query.split()
        
        return {
            "length": len(words),
            "is_specific": len(words) > 2,
            "likely_effective": len(words) >= 2,
            "recommendation_request": self.is_asking_for_recommendations(query),
            "category": self.extract_category_preference(query)
        }
