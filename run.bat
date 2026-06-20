@echo off
title Deepfake Detector Launcher
echo ===================================================
echo             DEEPFAKE DETECTOR LAUNCHER            
echo ===================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 goto nopython

REM Check if virtual environment exists
if exist venv\Scripts\activate.bat goto activate

echo [INFO] Creating Python virtual environment (venv)...
python -m venv venv
if errorlevel 1 goto venvfail

:activate
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 goto actfail

echo [INFO] Installing/Checking dependencies from requirements.txt...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 goto pipfail

echo [INFO] Launching default browser to http://127.0.0.1:5000...
start http://127.0.0.1:5000/

echo [INFO] Starting Flask web server...
python run.py
if errorlevel 1 goto runfail
goto end

:nopython
echo [ERROR] Python is not installed or not in your PATH.
echo Please install Python 3.9+ and try again.
pause
exit /b 1

:venvfail
echo [ERROR] Failed to create virtual environment.
pause
exit /b 1

:actfail
echo [ERROR] Failed to activate virtual environment.
pause
exit /b 1

:pipfail
echo [ERROR] Failed to install dependencies.
pause
exit /b 1

:runfail
echo [ERROR] Flask server exited with an error.
pause
exit /b 1

:end
