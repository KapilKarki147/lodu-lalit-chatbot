import React, { useState, useEffect } from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Chatbot from './pages/Chatbot';
import Dashboard from './pages/Dashboard';
import BrowseBooks from './pages/BrowseBooks';
import QuickTips from './pages/QuickTips';
import './styles/index.css';

function App() {
  const [darkMode, setDarkMode] = useState(true);

  return (
    <BrowserRouter>
      <div className={darkMode ? 'dark' : ''}>
        <Routes>
          <Route path="/" element={<Chatbot />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/browse-books" element={<BrowseBooks />} />
          <Route path="/quick-tips" element={<QuickTips />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
