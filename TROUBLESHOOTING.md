# Troubleshooting Guide

## Common Issues & Solutions

### 1. "ModuleNotFoundError: No module named 'fastapi'"

**Error**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
cd backend
pip install -r requirements.txt
```

**Why**: FastAPI dependencies not installed

---

### 2. "Port 8000 already in use"

**Error**: `Address already in use ('0.0.0.0', 8000)`

**Solution**:
```bash
# Find process using port 8000
netstat -ano | findstr :8000  # Windows
lsof -i :8000                 # Mac/Linux

# Kill the process or use different port
python -m uvicorn app.main:app --reload --port 8001
```

**Why**: Another service using the same port

---

### 3. "npm ERR! code ENOENT"

**Error**: `npm ERR! code ENOENT`

**Solution**:
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules
rm -rf node_modules

# Reinstall
npm install
```

**Why**: Corrupted node_modules or cache

---

### 4. "Cannot find module 'react'"

**Error**: `Cannot find module 'react'`

**Solution**:
```bash
cd frontend
npm install
```

**Why**: Dependencies not installed

---

### 5. "Excel file not found"

**Error**: `Excel file not found: Library Book title List 2025-26 .xlsx`

**Solution**:
```bash
# Make sure Excel file is in root directory (chai/)
# Check filename exactly matches
ls *.xlsx  # List all xlsx files

# If name is different, update convert_data.py
# Line: excel_file = Path(__file__).parent / "YOUR_EXACT_FILENAME.xlsx"
```

**Why**: Incorrect file path or naming

---

### 6. "pandas not installed"

**Error**: `ModuleNotFoundError: No module named 'pandas'`

**Solution**:
```bash
pip install pandas openpyxl
python convert_data.py
```

**Why**: pandas needed to read Excel files

---

### 7. "localhost:5173 shows blank page"

**Error**: Frontend loads but shows nothing

**Solution**:
```bash
# Check browser console (F12)
# Errors usually mean:
# 1. Backend not running (check http://localhost:8000)
# 2. API URL misconfigured

# Verify backend is running:
curl http://localhost:8000/health

# Should return: {"status": "healthy", "service": "AIDS Library Chatbot"}
```

**Why**: Communication issue between frontend and backend

---

### 8. "CORS error in browser console"

**Error**: 
```
Access to XMLHttpRequest blocked by CORS policy
```

**Solution**:
The backend CORS is configured, but ensure:
1. Backend is running on 8000
2. Frontend is running on 5173
3. Try accessing http://localhost:5173 not http://127.0.0.1:5173

**Why**: Browser security policy

---

### 9. "CSVfile not found" at startup

**Error**: `books.csv not found`

**Solution**:
```bash
# Run converter first
python convert_data.py

# Check if it created the file
ls backend/dataset/books.csv
```

**Why**: convert_data.py not run before starting backend

---

### 10. "Python 3.6 not supported"

**Error**: 
```
error: invalid syntax
```

**Solution**:
```bash
# Check Python version
python --version

# Must be 3.8+
# Download from https://www.python.org/downloads/
```

**Why**: Old Python version

---

### 11. "Chatbot not responding"

**Error**: Click send, nothing happens

**Solution**:
1. Check backend console for errors
2. Open DevTools (F12) → Network tab
3. Send message, look for API call
4. Check if request returns 200

```bash
# Test API manually
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello", "user_id": "test"}'
```

**Why**: Backend error or not processing requests

---

### 12. "Recommendations not working"

**Error**: Bot responds but no book recommendations

**Solution**:
1. Check if books.csv has data
2. Verify convert_data.py ran successfully
3. Check file path in data_manager.py

```bash
# Check if books loaded
wc -l backend/dataset/books.csv
# Should show more than 1 line
```

**Why**: books.csv not populated

---

### 13. "npm install takes forever"

**Error**: `npm install` stuck

**Solution**:
```bash
# Cancel with Ctrl+C
# Try with increased timeout
npm install --timeout=600000

# Or use yarn if available
yarn install
```

**Why**: Network issue or large downloads

---

### 14. "Vite build errors"

**Error**: `vite: command not found`

**Solution**:
```bash
cd frontend
npx vite  # Use with npx
```

**Why**: Vite not installed globally, but works with npx

---

### 15. "JSON decode error"

**Error**: `json.JSONDecodeError`

**Solution**:
```bash
# Verify JSON files are valid
python -m json.tool backend/dataset/users.json

# If error, reset files:
# Delete and restart backend to regenerate
rm backend/dataset/*.json
```

**Why**: Corrupted JSON files

---

## Debug Mode

### Backend Debug
```bash
# Enable debug logging
set PYTHONUNBUFFERED=1  # Windows
export PYTHONUNBUFFERED=1  # Mac/Linux

# Run with verbose
python -m uvicorn app.main:app --reload --log-level debug
```

### Frontend Debug
```bash
# Open DevTools
Press F12

# Check Console for errors
# Check Network for API calls
# Check Application → Storage for cached data
```

## Performance Issues

### Slow Recommendations
```bash
# TF-IDF calculation can be slow with large datasets
# Solution: Add caching to nlp_processor.py

# If chatbot freezes:
# 1. Check for large number of books (1000+)
# 2. Consider implementing pagination
# 3. Add request timeout limits
```

### Memory Usage
```bash
# If using lots of RAM:
# Frontend: Check for memory leaks in components
# Backend: Limit books loaded in memory

# Restart and clear cache
# Ctrl+Shift+Delete in browser
```

## Reset Everything

If nothing works:

```bash
# Clear all data and caches
rm -rf frontend/node_modules frontend/.vite
rm -rf backend/__pycache__
rm backend/dataset/*.json backend/dataset/books.csv
rm -rf ~/AppData/Local/pip/cache  # Windows pip cache

# Start fresh
python convert_data.py
cd backend && pip install -r requirements.txt
cd frontend && npm install
```

## Getting More Help

### Check Logs
```bash
# Backend logs appear in terminal
# Look for [ERROR] or [WARN] messages

# Frontend logs in Browser DevTools Console
# F12 → Console tab

# File logs (if any)
cat backend/dataset/activity_logs.json
```

### Common Error Messages

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError` | Missing package | `pip install` |
| `CORS error` | Backend not running | Start backend |
| `Port in use` | Another process | Use different port |
| `Cannot find module` | npm packages missing | `npm install` |
| `Excel not found` | Wrong path/name | Check filename |
| `No books in response` | CSV empty | Run `convert_data.py` |

## Quick Checklist

- [ ] Python 3.8+ installed?
- [ ] Node.js 16+ installed?
- [ ] Excel file in chai/ folder?
- [ ] Ran `python convert_data.py`?
- [ ] Backend installed (`pip install -r requirements.txt`)?
- [ ] Frontend installed (`npm install`)?
- [ ] Backend running on 8000?
- [ ] Frontend running on 5173?
- [ ] Browser showing no CORS errors?
- [ ] Can send messages without errors?

If all checked, everything should work!

---

## Still Having Issues?

1. **Read the error message carefully** - Often tells you exactly what's wrong
2. **Check the documentation** - See README.md, QUICKSTART.md
3. **Review the architecture** - See ARCHITECTURE.md
4. **Look at examples** - Check default API responses
5. **Test components individually** - Test backend API separately
6. **Google the error** - Most errors have solutions online

Good luck! 🚀
