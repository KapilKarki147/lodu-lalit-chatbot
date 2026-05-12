"""
Chatbot Engine - Orchestrates the AI library chatbot
Combines NLP processing with data management for intelligent responses
"""

from typing import Dict, Any, List
from .nlp_processor import NLPProcessor
from .data_manager import DataManager

class ChatbotEngine:
    """
    Core chatbot engine that processes queries and generates intelligent responses.
    Acts as the main interface between the frontend and backend systems.
    """
    
    def __init__(self):
        """Initialize chatbot with NLP and data manager"""
        self.nlp = NLPProcessor()
        self.data_manager = DataManager()
        self.conversation_history = []
    
    def process_message(self, user_message: str, user_id: str = None) -> Dict[str, Any]:
        """
        Process user message and generate intelligent response
        
        Args:
            user_message: The user's input query
            user_id: Optional user ID for personalization and logging
        
        Returns: Dictionary with response, suggestions, and metadata
        """
        
        # Log activity if user_id provided
        if user_id:
            self.data_manager.log_activity(user_id, "chatbot_query", user_message)
        
        # Store in conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
            "timestamp": self._get_timestamp()
        })
        
        # Classify query type
        query_type = self.nlp.classify_query(user_message)
        
        # Route to appropriate handler
        if query_type == "greeting":
            response = self.nlp.get_greeting_response(user_message)
            suggestions = ["Find Books", "Ask FAQ", "Get Recommendations", "My Bookings"]
            
        elif query_type == "faq":
            response = self.nlp.get_faq_response(user_message)
            if not response:
                response = "Let me search our FAQ database... Could you rephrase that?"
            suggestions = ["Library Hours", "Return Period", "Late Fees", "Other FAQs"]
            
        elif query_type == "recommendation":
            response, suggestions = self._handle_recommendation_query(user_message)
            
        elif query_type == "search":
            response, suggestions = self._handle_search_query(user_message)
            
        else:
            # General query - try to provide helpful response
            response, suggestions = self._handle_general_query(user_message)
        
        # Build response object
        bot_response = {
            "message": response,
            "suggestions": suggestions,
            "query_type": query_type,
            "timestamp": self._get_timestamp(),
            "has_books": False,
            "books": []
        }
        
        # Add books if present in any query type
        if suggestions and isinstance(suggestions, list) and len(suggestions) > 0 and isinstance(suggestions[0], dict):
            bot_response["has_books"] = True
            bot_response["books"] = suggestions
            bot_response["suggestions"] = ["Reserve Book", "View Details", "More Options"]
        
        # Store in history
        self.conversation_history.append({
            "role": "bot",
            "content": bot_response,
            "timestamp": self._get_timestamp()
        })
        
        return bot_response
    
    def _handle_recommendation_query(self, query: str) -> tuple[str, List[Any]]:
        """Handle book recommendation queries"""
        
        # Extract category preference
        category = self.nlp.extract_category_preference(query)
        
        # Get all books
        books = self.data_manager.get_all_books()
        
        # Filter by category if found
        if category:
            books = [b for b in books if category.lower() in b.get('category', '').lower()]
        
        # Rank by similarity
        ranked_books = self.nlp.rank_books_by_similarity(query, books)
        
        # Get top 5 recommendations
        top_recommendations = ranked_books[:5]
        
        if not top_recommendations:
            return "😕 I couldn't find matching books. Try searching for a specific author or subject!", []
        
        # Format response
        response = self._format_book_recommendations(top_recommendations)
        
        # Return ranked books as suggestions
        suggestions = [book[0] for book in top_recommendations]
        
        return response, suggestions
    
    def _handle_search_query(self, query: str) -> tuple[str, List[Any]]:
        """Handle book search queries"""
        
        # Extract search terms
        search_terms = self.nlp.extract_search_terms(query)
        
        if not search_terms:
            return "Please provide search terms like author name, book title, or subject!", []
        
        # Search for matching books
        all_books = self.data_manager.get_all_books()
        ranked_books = self.nlp.rank_books_by_similarity(query, all_books)
        
        # Get top results
        top_results = ranked_books[:6]
        
        if not top_results:
            return "📚 No books found. Would you like to try a different search?", []
        
        # Format response
        response = self._format_search_results(top_results)
        
        suggestions = [book[0] for book in top_results]
        
        return response, suggestions
    
    def _handle_general_query(self, query: str) -> tuple[str, List[Any]]:
        """Handle general queries"""
        
        # Try to find relevant books or information
        all_books = self.data_manager.get_all_books()
        
        if len(all_books) == 0:
            return "📚 Our library is being updated. Please try again later!", []
        
        # Search for related books
        ranked = self.nlp.rank_books_by_similarity(query, all_books)
        top_books = ranked[:3]
        
        response = "📚 Based on your query, here are some books that might interest you:\n\n"
        
        if top_books:
            response = self.nlp.generate_smart_response(query, [b[0] for b in top_books])
            suggestions = [b[0] for b in top_books]
        else:
            response = "How can I help you? You can:\n- Search for books\n- Get recommendations\n- Ask library FAQs\n- Check bookings"
            suggestions = []
        
        return response, suggestions
    
    def _format_book_recommendations(self, ranked_books: List[tuple]) -> str:
        """Format book recommendations into readable message"""
        response = "🎯 **Here are my top recommendations for you:**\n\n"
        
        for idx, (book, score) in enumerate(ranked_books[:5], 1):
            title = book.get('title', 'Unknown')
            author = book.get('author', 'Unknown')
            category = book.get('category', 'General')
            available = "✅ Available" if book.get('availability') else "❌ Currently Issued"
            
            response += f"{idx}. **{title}**\n"
            response += f"   Author: {author}\n"
            response += f"   Category: {category}\n"
            response += f"   Status: {available}\n\n"
        
        return response
    
    def _format_search_results(self, ranked_books: List[tuple]) -> str:
        """Format search results into readable message"""
        response = "🔍 **Search Results:**\n\n"
        
        for idx, (book, score) in enumerate(ranked_books[:6], 1):
            title = book.get('title', 'Unknown')
            author = book.get('author', 'Unknown')
            category = book.get('category', 'General')
            available = "✅ Available" if book.get('availability') else "❌ Issued"
            
            response += f"{idx}. **{title}** by {author}\n"
            response += f"   Category: {category} | {available}\n\n"
        
        return response
    
    def get_book_details(self, book_id: str) -> Dict[str, Any] | None:
        """Get detailed information about a specific book"""
        book = self.data_manager.get_book_by_id(book_id)
        
        if not book:
            return None
        
        # Enhance with availability info
        book['availability_text'] = "Available" if book.get('availability') else "Currently Issued"
        
        return book
    
    def get_similar_books(self, book_id: str, limit: int = 4) -> List[Dict[str, Any]]:
        """Get books similar to a given book"""
        book = self.data_manager.get_book_by_id(book_id)
        
        if not book:
            return []
        
        # Get all books and rank by similarity
        all_books = self.data_manager.get_all_books()
        
        # Create query from book attributes
        query = f"{book.get('title')} {book.get('category')} {book.get('keywords')}"
        
        ranked = self.nlp.rank_books_by_similarity(query, all_books)
        
        # Exclude the original book and return similar ones
        similar = [b for b, score in ranked if b.get('id') != book_id][:limit]
        
        return similar
    
    def get_conversation_history(self) -> List[Dict[str, Any]]:
        """Get current conversation history"""
        return self.conversation_history
    
    def clear_conversation_history(self) -> None:
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_quick_suggestions(self) -> List[str]:
        """Get quick action suggestions for users"""
        return [
            "💡 Find Python Books",
            "🤖 AI & Machine Learning",
            "📊 Data Science Resources",
            "❓ Ask Library FAQ",
            "👥 My Bookings",
            "📚 Popular Books"
        ]
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_system_stats(self) -> Dict[str, Any]:
        """Get system statistics"""
        stats = self.data_manager.get_statistics()
        return stats
