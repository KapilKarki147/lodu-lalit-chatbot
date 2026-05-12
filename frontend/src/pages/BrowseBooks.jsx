import { useState, useEffect } from 'react';
import { Search } from 'lucide-react';
import { motion } from 'framer-motion';
import { getAllBooks, getCategories } from '../services/api';
import BookCard from '../components/BookCard';

export default function BrowseBooks() {
  const [books, setBooks] = useState([]);
  const [filteredBooks, setFilteredBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [categories, setCategories] = useState([]);

  useEffect(() => {
    loadBooks();
    loadCategories();
  }, []);

  const loadBooks = async () => {
    try {
      setLoading(true);
      const response = await getAllBooks(0, 100);
      // Handle both array and object response formats
      const booksData = Array.isArray(response) ? response : response.books || [];
      setBooks(booksData);
      setFilteredBooks(booksData);
    } catch (error) {
      console.error('Error loading books:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadCategories = async () => {
    try {
      const response = await getCategories();
      // Handle both array and object response formats
      const cats = Array.isArray(response) ? response : response.categories || [];
      setCategories(['All', ...cats]);
    } catch (error) {
      console.error('Error loading categories:', error);
    }
  };

  const handleSearch = (term) => {
    setSearchTerm(term);
    filterBooks(term, selectedCategory);
  };

  const handleCategoryChange = (category) => {
    setSelectedCategory(category);
    filterBooks(searchTerm, category);
  };

  const filterBooks = (search, category) => {
    let filtered = books;

    // Filter by search term
    if (search.trim()) {
      filtered = filtered.filter(book =>
        book.title.toLowerCase().includes(search.toLowerCase()) ||
        book.author.toLowerCase().includes(search.toLowerCase()) ||
        book.keywords.toLowerCase().includes(search.toLowerCase())
      );
    }

    // Filter by category
    if (category !== 'All') {
      filtered = filtered.filter(book => book.category === category);
    }

    setFilteredBooks(filtered);
  };

  const handleReserve = (book) => {
    alert(`Book "${book.title}" reserved! Valid for 2 days.`);
  };

  const handleViewDetails = (book) => {
    alert(`Book: ${book.title}\nAuthor: ${book.author}\nCategory: ${book.category}\nShelf: ${book.shelf_number}`);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-8"
        >
          <h1 className="text-4xl font-bold text-white mb-2">📚 Browse Library Books</h1>
          <p className="text-gray-300">Explore our collection of {books.length} books</p>
        </motion.div>

        {/* Search Bar */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="mb-8"
        >
          <div className="relative">
            <Search className="absolute left-4 top-4 text-purple-400" size={20} />
            <input
              type="text"
              placeholder="Search books by title, author, or keywords..."
              value={searchTerm}
              onChange={(e) => handleSearch(e.target.value)}
              className="w-full pl-12 pr-4 py-3 bg-gray-800/50 border border-purple-500/30 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:border-purple-500"
            />
          </div>
        </motion.div>

        {/* Category Filter */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="mb-8 flex gap-2 overflow-x-auto pb-2"
        >
          {categories.map(category => (
            <button
              key={category}
              onClick={() => handleCategoryChange(category)}
              className={`px-4 py-2 rounded-lg whitespace-nowrap font-medium transition ${
                selectedCategory === category
                  ? 'bg-gradient-to-r from-purple-500 to-pink-500 text-white'
                  : 'bg-gray-800/50 text-gray-300 hover:bg-gray-700/50'
              }`}
            >
              {category}
            </button>
          ))}
        </motion.div>

        {/* Loading State */}
        {loading && (
          <div className="flex justify-center items-center py-12">
            <div className="animate-spin">
              <div className="w-12 h-12 border-4 border-purple-500 border-t-pink-500 rounded-full"></div>
            </div>
          </div>
        )}

        {/* Books Grid */}
        {!loading && (
          <>
            {filteredBooks.length > 0 ? (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.3 }}
                className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6"
              >
                {filteredBooks.map((book, index) => (
                  <motion.div
                    key={book.id}
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: index * 0.05 }}
                  >
                    <BookCard
                      book={book}
                      onViewDetails={() => handleViewDetails(book)}
                      onReserve={() => handleReserve(book)}
                    />
                  </motion.div>
                ))}
              </motion.div>
            ) : (
              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="text-center py-12"
              >
                <div className="text-6xl mb-4">📭</div>
                <p className="text-gray-300 text-lg">No books found matching your criteria.</p>
                <p className="text-gray-400">Try adjusting your search or category filters.</p>
              </motion.div>
            )}

            {/* Stats */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.4 }}
              className="mt-12 text-center text-gray-400"
            >
              <p>Showing {filteredBooks.length} of {books.length} books</p>
            </motion.div>
          </>
        )}
      </div>
    </div>
  );
}
