import React from 'react';
import { motion } from 'framer-motion';
import { Sparkles } from 'lucide-react';

export default function QuickSuggestions({ onSuggestionClick }) {
  const suggestions = [
    { emoji: '💡', text: 'Find Python Books', query: 'Show me Python books' },
    { emoji: '🤖', text: 'AI & ML', query: 'Recommend AI and machine learning books' },
    { emoji: '📊', text: 'Data Science', query: 'Suggest data science books' },
    { emoji: '❓', text: 'Library FAQ', query: 'What are the library hours?' },
    { emoji: '👥', text: 'My Bookings', query: 'Show my book bookings' },
    { emoji: '📚', text: 'Popular Books', query: 'Show most popular books' },
  ];

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: 0.3 }}
      className="mt-6"
    >
      <div className="flex items-center gap-2 mb-3">
        <Sparkles className="w-4 h-4 text-purple-400" />
        <p className="text-xs text-gray-400">Quick actions</p>
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2">
        {suggestions.map((suggestion, idx) => (
          <motion.button
            key={idx}
            whileHover={{ scale: 1.05, y: -2 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => onSuggestionClick(suggestion.query)}
            className="group px-3 py-2 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 hover:border-purple-500/50 transition flex flex-col items-center gap-1"
          >
              <span className="text-lg">{suggestion.emoji}</span>
              <span className="text-xs text-gray-300 group-hover:text-white transition text-center truncate">
                {suggestion.text}
              </span>
            </motion.button>
        ))}
      </div>
    </motion.div>
  );
}
