@echo off
REM Build and run the Docker image locally for testing
REM Windows batch script version

echo.
echo AIDS Library Chatbot - Docker Build ^& Run Script
echo ==================================================
echo.

REM Check Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker not found. Please install Docker first.
    exit /b 1
)

echo [INFO] Building Docker image...
docker build -t aids-library-chatbot:latest .

if %errorlevel% neq 0 (
    echo [ERROR] Build failed!
    exit /b 1
)

echo [SUCCESS] Build successful!
echo.
echo [INFO] Running container...
echo [INFO] Access the app at: http://localhost:7860
echo [INFO] Press Ctrl+C to stop
echo.

docker run -p 7860:7860 ^
    --name aids-library-test ^
    --rm ^
    aids-library-chatbot:latest

echo.
echo [SUCCESS] Container stopped
pause
