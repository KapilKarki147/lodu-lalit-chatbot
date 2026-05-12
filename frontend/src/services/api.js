import axios from 'axios';

const API_BASE_URL = '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Chat endpoints
export const sendMessage = async (message, userId = null) => {
  const response = await api.post('/chat', {
    message,
    user_id: userId,
  });
  return response.data;
};

export const getChatSuggestions = async () => {
  const response = await api.get('/chat/suggestions');
  return response.data;
};

export const getChatHistory = async () => {
  const response = await api.get('/chat/history');
  return response.data;
};

export const clearChatHistory = async () => {
  const response = await api.post('/chat/clear');
  return response.data;
};

// Book endpoints
export const getAllBooks = async (skip = 0, limit = 50) => {
  const response = await api.get('/books', {
    params: { skip, limit },
  });
  return response.data;
};

export const getBook = async (bookId) => {
  const response = await api.get(`/books/${bookId}`);
  return response.data;
};

export const searchBooks = async (query) => {
  const response = await api.get('/books/search', {
    params: { q: query },
  });
  return response.data;
};

export const getBooksByCategory = async (category) => {
  const response = await api.get(`/books/category/${category}`);
  return response.data;
};

export const getCategories = async () => {
  const response = await api.get('/books/categories');
  return response.data;
};

// Recommendation endpoints
export const getRecommendations = async (query, category = null, limit = 5) => {
  const response = await api.post('/recommendations', {
    query,
    category,
    limit,
  });
  return response.data;
};

// Booking endpoints
export const createBooking = async (studentId, bookId) => {
  const response = await api.post('/bookings', {
    student_id: studentId,
    book_id: bookId,
  });
  return response.data;
};

export const getStudentBookings = async (studentId) => {
  const response = await api.get(`/bookings/${studentId}`);
  return response.data;
};

export const getPendingBookings = async (studentId) => {
  const response = await api.get(`/bookings/pending/${studentId}`);
  return response.data;
};

// Issued books endpoints
export const getIssuedBooks = async (studentId) => {
  const response = await api.get(`/issued-books/${studentId}`);
  return response.data;
};

export const returnBook = async (issueId) => {
  const response = await api.post('/issued-books/return', {
    issue_id: issueId,
  });
  return response.data;
};

// Authentication endpoints
export const login = async (email, password) => {
  const response = await api.post('/auth/login', {
    email,
    password,
  });
  return response.data;
};

export const getUser = async (userId) => {
  const response = await api.get(`/auth/user/${userId}`);
  return response.data;
};

// Dashboard endpoints
export const getDashboardStats = async () => {
  const response = await api.get('/dashboard/stats');
  return response.data;
};

export const getPopularBooks = async (limit = 10) => {
  const response = await api.get('/dashboard/popular-books', {
    params: { limit },
  });
  return response.data;
};

export const getOverdueBooks = async () => {
  const response = await api.get('/dashboard/overdue-books');
  return response.data;
};

export default api;
