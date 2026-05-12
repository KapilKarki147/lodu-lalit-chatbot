import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { BarChart3, Book, Users, AlertCircle, TrendingUp, Clock } from 'lucide-react';
import { getDashboardStats, getPopularBooks, getOverdueBooks } from '../services/api';

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [popularBooks, setPopularBooks] = useState([]);
  const [overdueBooks, setOverdueBooks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [statsData, popBooks, overdueData] = await Promise.all([
        getDashboardStats(),
        getPopularBooks(5),
        getOverdueBooks()
      ]);

      setStats(statsData);
      setPopularBooks(popBooks.popular_books || []);
      setOverdueBooks(overdueData.overdue_books || []);
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const StatCard = ({ icon: Icon, label, value, color }) => (
    <motion.div
      whileHover={{ scale: 1.05 }}
      className="glass rounded-xl p-6 border border-white/10"
    >
      <div className="flex items-center justify-between">
        <div>
          <p className="text-gray-400 text-sm mb-2">{label}</p>
          <p className="text-3xl font-bold text-white">{value}</p>
        </div>
        <Icon className={`w-12 h-12 ${color}`} />
      </div>
    </motion.div>
  );

  if (loading) {
    return (
      <div className="h-screen flex items-center justify-center bg-gray-950">
        <div className="animate-pulse text-white">Loading dashboard...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-950 p-8">
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8"
      >
        <h1 className="text-4xl font-bold text-white mb-2">Library Dashboard</h1>
        <p className="text-gray-400">Real-time statistics and insights</p>
      </motion.div>

      {/* Stats Grid */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ staggerChildren: 0.1 }}
        className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8"
      >
        {stats && (
          <>
            <StatCard
              icon={Book}
              label="Total Books"
              value={stats.total_books || 0}
              color="text-blue-400"
            />
            <StatCard
              icon={Users}
              label="Total Students"
              value={stats.total_students || 0}
              color="text-green-400"
            />
            <StatCard
              icon={TrendingUp}
              label="Issued Books"
              value={stats.issued_books || 0}
              color="text-purple-400"
            />
            <StatCard
              icon={AlertCircle}
              label="Overdue Books"
              value={stats.overdue_books || 0}
              color="text-red-400"
            />
          </>
        )}
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Popular Books */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="glass rounded-xl p-6 border border-white/10"
        >
          <h2 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
            <TrendingUp className="w-5 h-5 text-purple-400" />
            Most Issued Books
          </h2>
          <div className="space-y-4">
            {popularBooks.map((item, idx) => (
              <motion.div
                key={idx}
                whileHover={{ x: 5 }}
                className="p-4 bg-white/5 rounded-lg border border-white/10 hover:border-purple-500/50 transition"
              >
                <div className="flex justify-between items-start mb-2">
                  <h3 className="text-white font-semibold">{item.book?.title || 'Unknown'}</h3>
                  <span className="text-purple-400 font-bold">{item.issue_count}x</span>
                </div>
                <p className="text-sm text-gray-400">{item.book?.author || 'Unknown Author'}</p>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Overdue Books */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="glass rounded-xl p-6 border border-white/10"
        >
          <h2 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
            <Clock className="w-5 h-5 text-red-400" />
            Overdue Books
          </h2>
          <div className="space-y-4">
            {overdueBooks.length === 0 ? (
              <p className="text-gray-400 text-center py-8">✅ No overdue books!</p>
            ) : (
              overdueBooks.slice(0, 5).map((item, idx) => (
                <motion.div
                  key={idx}
                  whileHover={{ x: 5 }}
                  className="p-4 bg-red-500/10 rounded-lg border border-red-500/30 hover:border-red-500/50 transition"
                >
                  <div className="flex justify-between items-start mb-2">
                    <h3 className="text-white font-semibold">{item.book?.title || 'Unknown'}</h3>
                    <span className="text-red-400 font-bold">₹{item.late_fee}</span>
                  </div>
                  <p className="text-sm text-gray-400">
                    {item.days_overdue} day(s) overdue
                  </p>
                </motion.div>
              ))
            )}
          </div>
        </motion.div>
      </div>
    </div>
  );
}
