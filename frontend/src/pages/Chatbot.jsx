import React, { useState, useRef, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { Send, Book, MessageSquare, BarChart3, Menu, X, Zap } from 'lucide-react';
import { sendMessage, getChatSuggestions } from '../services/api';
import ChatMessage from '../components/ChatMessage';
import BookCard from '../components/BookCard';
import QuickSuggestions from '../components/QuickSuggestions';
import '../styles/index.css';

export default function Chatbot() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: 'bot',
      content: '👋 Welcome to AIDS Department Library Chatbot! I\'m your intelligent library assistant. How can I help you today?',
      type: 'greeting',
      suggestions: ['📚 Browse Books', '💡 Get Recommendations', '❓ Ask FAQ', '📖 My Bookings']
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const messagesEndRef = useRef(null);
  const [suggestions, setSuggestions] = useState([]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();

    if (!input.trim()) return;

    // Add user message
    const userMessage = {
      id: messages.length + 1,
      role: 'user',
      content: input,
      timestamp: new Date()
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await sendMessage(input, 'user_guest');

      const botMessage = {
        id: messages.length + 2,
        role: 'bot',
        content: response.message,
        type: response.query_type,
        suggestions: response.suggestions,
        books: response.books || [],
        has_books: response.has_books,
        timestamp: new Date()
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      console.error('Error:', error);
      const errorMessage = {
        id: messages.length + 2,
        role: 'bot',
        content: '❌ Sorry, something went wrong. Please try again.',
        type: 'error'
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const handleQuickAction = async (action) => {
    setInput(action);
    // Auto-send after setting input
    setTimeout(() => {
      handleSendMessage({ preventDefault: () => {} });
    }, 100);
  };

  return (
    <div className="flex h-screen bg-gray-950">
      {/* Sidebar */}
      <motion.div
        initial={false}
        animate={{ x: sidebarOpen ? 0 : -300 }}
        className="fixed left-0 top-0 h-full w-72 glass border-r border-white/10 p-6 z-40 lg:relative lg:translate-x-0"
      >
        <div className="flex justify-between items-center mb-8">
          <div className="flex items-center gap-2">
            <Book className="w-6 h-6 text-purple-400" />
            <span className="text-xl font-bold gradient-text">CHAI Library</span>
          </div>
          <button
            onClick={() => setSidebarOpen(false)}
            className="lg:hidden text-white hover:bg-white/10 p-2 rounded-lg"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <nav className="space-y-4">
          {[
            { icon: MessageSquare, label: 'Chat', href: '/' },
            { icon: BarChart3, label: 'Dashboard', href: '/dashboard' },
            { icon: Book, label: 'Browse Books', href: '/browse-books' },
            { icon: Zap, label: 'Quick Tips', href: '/quick-tips' }
          ].map((item, idx) => (
            <motion.div
              key={idx}
              whileHover={{ x: 5 }}
            >
              <Link
                to={item.href}
                onClick={() => setSidebarOpen(false)}
                className="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-white/10 transition"
              >
                <item.icon className="w-5 h-5 text-purple-400" />
                <span className="text-white">{item.label}</span>
              </Link>
            </motion.div>
          ))}
        </nav>

        <div className="absolute bottom-0 left-0 right-0 p-6 glass border-t border-white/10">
          <p className="text-xs text-gray-400">Powered by AI • v1.0</p>
        </div>
      </motion.div>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col h-screen">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass border-b border-white/10 px-6 py-4 flex items-center justify-between"
        >
          <div className="flex items-center gap-4">
            <button
              onClick={() => setSidebarOpen(!sidebarOpen)}
              className="lg:hidden text-white hover:bg-white/10 p-2 rounded-lg"
            >
              <Menu className="w-5 h-5" />
            </button>
            <div>
              <h1 className="text-white font-bold">AIDS Library Assistant</h1>
              <p className="text-xs text-gray-400">Always here to help 🤖</p>
            </div>
          </div>
          <div className="flex items-center gap-2 px-4 py-2 bg-green-500/20 rounded-full">
            <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
            <span className="text-xs text-green-400">Online</span>
          </div>
        </motion.div>

        {/* Messages Container */}
        <div className="flex-1 overflow-y-auto px-6 py-8 space-y-6">
          <AnimatePresence>
            {messages.map((msg, idx) => (
              <ChatMessage
                key={msg.id}
                message={msg}
                onActionClick={handleQuickAction}
              />
            ))}
          </AnimatePresence>

          {loading && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="flex items-center gap-3 text-gray-400"
            >
              <div className="flex gap-1">
                <div className="w-2 h-2 bg-purple-400 rounded-full typing"></div>
                <div className="w-2 h-2 bg-purple-400 rounded-full typing" style={{ animationDelay: '0.2s' }}></div>
                <div className="w-2 h-2 bg-purple-400 rounded-full typing" style={{ animationDelay: '0.4s' }}></div>
              </div>
              <span className="text-sm">Assistant is thinking...</span>
            </motion.div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Input Area */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass border-t border-white/10 p-6"
        >
          <form onSubmit={handleSendMessage} className="flex gap-3">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask me anything about our library..."
              className="flex-1 bg-white/10 border border-white/20 rounded-full px-6 py-3 text-white placeholder-gray-400 focus:border-purple-500 focus:outline-none focus:ring-2 focus:ring-purple-500/20"
            />
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              type="submit"
              disabled={loading}
              className="bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-full px-6 py-3 hover:shadow-lg hover:shadow-purple-500/50 disabled:opacity-50 transition flex items-center gap-2"
            >
              <Send className="w-5 h-5" />
              <span className="hidden sm:inline">Send</span>
            </motion.button>
          </form>

          {/* Quick Suggestions */}
          <QuickSuggestions onSuggestionClick={handleQuickAction} />
        </motion.div>
      </div>
    </div>
  );
}
