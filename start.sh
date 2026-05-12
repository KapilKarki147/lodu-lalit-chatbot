#!/bin/bash

# AIDS Department - Smart Library Chatbot
# Quick Start Script for Linux/Mac

echo "🚀 Starting AIDS Library Chatbot System..."

# Step 1: Convert Excel to CSV
echo ""
echo "[1/3] Converting Excel data to CSV..."
python3 convert_data.py

# Step 2: Start Backend
echo ""
echo "[2/3] Starting Backend Server..."
echo "📡 Backend will run on: http://localhost:8000"
cd backend
pip3 install -r requirements.txt
python3 -m uvicorn app.main:app --reload &
BACKEND_PID=$!

# Step 3: Start Frontend
echo ""
echo "[3/3] Starting Frontend Development Server..."
echo "🎨 Frontend will run on: http://localhost:5173"
cd ../frontend
npm install
npm run dev &
FRONTEND_PID=$!

echo ""
echo "✅ Both servers started!"
echo ""
echo "🌐 Open your browser: http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop all servers"

wait
