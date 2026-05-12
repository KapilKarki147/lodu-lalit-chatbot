# Windows Quick Start Script

## Run All in One Command

### For Windows Command Prompt:
```batch
@echo off
echo Starting AIDS Library Chatbot System...
cd /d %~dp0

echo.
echo [1/3] Converting Excel data to CSV...
python convert_data.py

echo.
echo [2/3] Starting Backend Server...
start cmd /k "cd backend && pip install -r requirements.txt && python -m uvicorn app.main:app --reload"

echo.
echo [3/3] Starting Frontend Development Server...
timeout /t 3 /nobreak
start cmd /k "cd frontend && npm install && npm run dev"

echo.
echo ✅ System starting... Open http://localhost:5173 in your browser
pause
```

### For Windows PowerShell:
```powershell
Write-Host "Starting AIDS Library Chatbot System..."

Write-Host "[1/3] Converting Excel data to CSV..."
python convert_data.py

Write-Host "[2/3] Starting Backend Server..."
Start-Process -FilePath "cmd.exe" -ArgumentList "/c cd backend && pip install -r requirements.txt && python -m uvicorn app.main:app --reload"

Write-Host "[3/3] Starting Frontend Development Server..."
Start-Sleep -Seconds 3
Start-Process -FilePath "cmd.exe" -ArgumentList "/c cd frontend && npm install && npm run dev"

Write-Host "✅ System starting... Open http://localhost:5173 in your browser"
```

## Manual Steps (if above doesn't work)

### Terminal 1 - Backend:
```bash
python convert_data.py
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Terminal 2 - Frontend:
```bash
cd frontend
npm install
npm run dev
```

### Browser:
```
http://localhost:5173
```
