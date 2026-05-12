import React from 'react';
import { motion } from 'framer-motion';
import { BookOpen, User, Bot } from 'lucide-react';
import BookCard from './BookCard';

export default function ChatMessage({ message, onActionClick }) {
  const isUser = message.role === 'user';

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -20 }}
      transition={{ duration: 0.3 }}
      className={`flex ${isUser ? 'justify-end' : 'justify-start'}`}
    >
      {!isUser && (
        <motion.div
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          className="mr-3 mt-1"
        >
          <div className="w-8 h-8 rounded-full bg-gradient-to-r from-purple-500 to-pink-500 flex items-center justify-center">
            <Bot className="w-5 h-5 text-white" />
          </div>
        </motion.div>
      )}

      <div className={`max-w-xs lg:max-w-md ${isUser ? 'mr-3' : ''}`}>
        {/* Main Message */}
        <motion.div
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          className={`rounded-2xl px-4 py-3 ${
            isUser
              ? 'bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-br-none'
              : 'bg-gray-800 text-gray-100 rounded-bl-none border border-gray-700'
          }`}
        >
          <p className="text-sm leading-relaxed whitespace-pre-wrap">
            {typeof message.content === 'string' ? message.content : message.content}
          </p>
        </motion.div>

        {/* Books Display */}
        {!isUser && message.has_books && message.books && message.books.length > 0 && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="mt-4 space-y-3"
          >
            {message.books.map((book, idx) => (
              <BookCard
                key={idx}
                book={book}
                onViewDetails={() => onActionClick?.(`Tell me more about ${book.title}`)}
                onReserve={() => onActionClick?.(`Reserve ${book.title}`)}
              />
            ))}
          </motion.div>
        )}

        {/* Action Buttons */}
        {!isUser && message.suggestions && message.suggestions.length > 0 && (
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="mt-4 flex flex-wrap gap-2"
          >
            {message.suggestions.map((suggestion, idx) => (
              <motion.button
                key={idx}
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                onClick={() => onActionClick?.(suggestion)}
                className="px-3 py-2 rounded-lg bg-white/10 hover:bg-white/20 text-gray-200 text-xs font-medium transition border border-white/10 hover:border-white/30"
              >
                {suggestion}
              </motion.button>
            ))}
          </motion.div>
        )}
      </div>

      {isUser && (
        <motion.div
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          className="ml-3 mt-1"
        >
          <div className="w-8 h-8 rounded-full bg-blue-500 flex items-center justify-center">
            <User className="w-5 h-5 text-white" />
          </div>
        </motion.div>
      )}
    </motion.div>
  );
}
