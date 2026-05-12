import React from 'react';
import { motion } from 'framer-motion';
import { BookOpen, MapPin, Check, X } from 'lucide-react';

export default function BookCard({ book, onViewDetails, onReserve }) {
  const available = book.availability;

  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className="glass rounded-lg p-4 border border-white/10 hover:border-purple-500/50 transition"
    >
      <div className="flex gap-4">
        {/* Book Icon */}
        <div className="flex-shrink-0">
          <div className="w-12 h-16 bg-gradient-to-br from-purple-500 to-pink-500 rounded-lg flex items-center justify-center">
            <BookOpen className="w-6 h-6 text-white" />
          </div>
        </div>

        {/* Book Details */}
        <div className="flex-1 min-w-0">
          <h3 className="font-semibold text-white text-sm truncate">
            {book.title || 'Unknown Title'}
          </h3>
          <p className="text-xs text-gray-400 truncate">
            by {book.author || 'Unknown Author'}
          </p>

          <div className="mt-2 flex items-center gap-2">
            <span className="text-xs px-2 py-1 rounded-full bg-purple-500/20 text-purple-300">
              {book.category || 'General'}
            </span>
            <span className={`text-xs px-2 py-1 rounded-full flex items-center gap-1 ${
              available
                ? 'bg-green-500/20 text-green-300'
                : 'bg-red-500/20 text-red-300'
            }`}>
              {available ? <Check className="w-3 h-3" /> : <X className="w-3 h-3" />}
              {available ? 'Available' : 'Issued'}
            </span>
          </div>

          {book.shelf_number && (
            <p className="text-xs text-gray-500 mt-1 flex items-center gap-1">
              <MapPin className="w-3 h-3" />
              Shelf: {book.shelf_number}
            </p>
          )}
        </div>

        {/* Actions */}
        <div className="flex-shrink-0 flex flex-col gap-2">
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={onViewDetails}
            className="px-3 py-1 text-xs rounded-lg bg-white/10 hover:bg-white/20 text-gray-200 transition"
          >
            Details
          </motion.button>
          {available && (
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={onReserve}
              className="px-3 py-1 text-xs rounded-lg bg-green-500/20 hover:bg-green-500/30 text-green-300 transition"
            >
              Reserve
            </motion.button>
          )}
        </div>
      </div>
    </motion.div>
  );
}
