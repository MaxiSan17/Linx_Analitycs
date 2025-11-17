@echo off
echo ========================================
echo Starting NL-SQL Terminal
echo ========================================
echo.

echo Starting Backend API (port 8000)...
start "Backend API" cmd /k python main.py

timeout /t 3 /nobreak >nul

echo Starting Frontend (port 3000)...
start "Frontend" cmd /k python frontend\serve.py

echo.
echo ========================================
echo Both servers started!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit this window
echo (servers will continue running in separate windows)
pause >nul
