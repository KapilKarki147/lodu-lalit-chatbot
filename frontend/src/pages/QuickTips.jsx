import { motion } from 'framer-motion';
import { Clock, User, Phone, AlertCircle, BookOpen, Gift, RefreshCw, Archive } from 'lucide-react';

export default function QuickTips() {
  const tips = [
    {
      icon: <Clock className="w-8 h-8" />,
      title: "Library Timings",
      content: "8:30 AM to 3:30 PM (Weekdays Only)\nClosed on weekends and holidays",
      color: "from-blue-500 to-cyan-500"
    },
    {
      icon: <User className="w-8 h-8" />,
      title: "Library Coordinator",
      content: "Dr. Vishal Puranik\nReach out for any library-related queries",
      color: "from-purple-500 to-pink-500"
    },
    {
      icon: <Phone className="w-8 h-8" />,
      title: "Support Contact",
      content: "📧 kapil.karki@dypic.in\nFeel free to send any queries",
      color: "from-green-500 to-emerald-500"
    },
    {
      icon: <BookOpen className="w-8 h-8" />,
      title: "Return Period",
      content: "Books must be returned within 20 days from issue date\nEnsures fair access for all students",
      color: "from-orange-500 to-red-500"
    },
    {
      icon: <AlertCircle className="w-8 h-8" />,
      title: "Late Fee Policy",
      content: "₹2 per day after return date\nReturn on time to avoid charges!",
      color: "from-red-500 to-pink-500"
    },
    {
      icon: <Gift className="w-8 h-8" />,
      title: "Book Issuance Limit",
      content: "Students can issue up to 4 books at a time\nOnce returned, you can issue more",
      color: "from-yellow-500 to-orange-500"
    },
    {
      icon: <RefreshCw className="w-8 h-8" />,
      title: "Booking Policy",
      content: "Online booking is valid for 2 days only\nBook expires if not collected within 2 days",
      color: "from-indigo-500 to-purple-500"
    },
    {
      icon: <Archive className="w-8 h-8" />,
      title: "Reference Books",
      content: "Available ONLY inside the library\nCannot be issued out",
      color: "from-teal-500 to-green-500"
    }
  ];

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1
      }
    }
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: { duration: 0.5 }
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-12 text-center"
        >
          <h1 className="text-4xl font-bold text-white mb-2">💡 Quick Tips & Library Info</h1>
          <p className="text-gray-300">Everything you need to know about our library</p>
        </motion.div>

        {/* Tips Grid */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate="visible"
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12"
        >
          {tips.map((tip, index) => (
            <motion.div
              key={index}
              variants={itemVariants}
              className={`bg-gradient-to-br ${tip.color} p-0.5 rounded-xl`}
            >
              <div className="bg-gray-900 rounded-lg p-6 h-full">
                <div className="text-white mb-3">{tip.icon}</div>
                <h3 className="text-lg font-bold text-white mb-2">{tip.title}</h3>
                <p className="text-gray-300 text-sm whitespace-pre-line">{tip.content}</p>
              </div>
            </motion.div>
          ))}
        </motion.div>

        {/* Department Info Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
          className="bg-gradient-to-r from-purple-600 to-pink-600 p-0.5 rounded-xl mb-12"
        >
          <div className="bg-gray-900 rounded-lg p-8">
            <h2 className="text-2xl font-bold text-white mb-4">🎓 Department Information</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-gray-300">
              <div>
                <p className="font-semibold text-white mb-2">Department:</p>
                <p>Artificial Intelligence and Data Science (AIDS) Department</p>
              </div>
              <div>
                <p className="font-semibold text-white mb-2">Library Hours:</p>
                <p>Monday - Friday: 8:30 AM to 3:30 PM</p>
              </div>
              <div>
                <p className="font-semibold text-white mb-2">Coordinator:</p>
                <p>Dr. Vishal Puranik</p>
              </div>
              <div>
                <p className="font-semibold text-white mb-2">Support Email:</p>
                <p className="text-purple-300">kapil.karki@dypic.in</p>
              </div>
            </div>
          </div>
        </motion.div>

        {/* FAQ Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
        >
          <h2 className="text-2xl font-bold text-white mb-6">❓ Frequently Asked Questions</h2>
          
          <div className="space-y-4">
            {[
              {
                q: "Can I issue reference books?",
                a: "No, reference books are only available inside the library and cannot be issued out."
              },
              {
                q: "What if I lose a book?",
                a: "Inform the library coordinator immediately. You may need to replace the book or follow department replacement rules."
              },
              {
                q: "Can I renew a book?",
                a: "Yes, you can renew a book once for an additional 20 days, provided no other student has requested it."
              },
              {
                q: "What happens if my booking expires?",
                a: "If you don't collect a reserved book within 2 days, the booking expires automatically. You can make a new reservation."
              }
            ].map((faq, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.7 + index * 0.1 }}
                className="bg-gray-800/50 border border-purple-500/30 rounded-lg p-6 hover:border-purple-500/60 transition"
              >
                <p className="text-lg font-semibold text-white mb-2">{faq.q}</p>
                <p className="text-gray-300">{faq.a}</p>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Footer Info */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.8 }}
          className="mt-12 text-center bg-gradient-to-r from-gray-800 to-gray-900 border border-gray-700 rounded-lg p-6"
        >
          <p className="text-gray-400 text-sm">
            🤝 For more detailed information, visit us during library hours or contact our support team.
          </p>
          <p className="text-gray-500 text-xs mt-3">
            AIDS Department Library • Powered by AI Assistant v1.0
          </p>
        </motion.div>
      </div>
    </div>
  );
}
