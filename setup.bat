@echo off
REM Script setup untuk AI Bias Auditor
REM Jalankan file ini pertama kali untuk setup environment

echo ========================================
echo   AI BIAS AUDITOR 2025
echo   Setup Script
echo ========================================
echo.

REM Check Python installation
py -3.11 --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python 3.11 tidak ditemukan!
    echo Silakan install Python 3.11 dari https://python.org
    pause
    exit /b 1
)

echo [1/4] Python 3.11 ditemukan!
py -3.11 --version

REM Create virtual environment with Python 3.11
echo.
echo [2/4] Membuat virtual environment dengan Python 3.11...
py -3.11 -m venv venv

REM Activate virtual environment
echo.
echo [3/4] Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo.
echo [4/4] Installing dependencies...
echo Ini mungkin memakan waktu beberapa menit...
pip install --upgrade pip
pip install -r requirements.txt

REM Success message
echo.
echo ========================================
echo   SETUP BERHASIL!
echo ========================================
echo.
echo Untuk menjalankan dashboard:
echo   1. Double-click file "run_dashboard.bat"
echo   Atau
echo   2. Jalankan manual:
echo      venv\Scripts\activate
echo      streamlit run dashboard\app.py
echo.
pause
