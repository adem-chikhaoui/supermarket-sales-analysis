@echo off
echo ===================================
echo  Sales Analyzer SaaS - Quick Start
echo ===================================
echo.

echo [1/2] Starting Backend...
start cmd /k "cd backend && venv\Scripts\activate && python run.py"
timeout /t 3 /nobreak >nul

echo [2/2] Starting Frontend...
start cmd /k "cd frontend && npm run dev"

echo.
echo ===================================
echo  Servers Starting...
echo ===================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:5173
echo API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit this window...
pause >nul
