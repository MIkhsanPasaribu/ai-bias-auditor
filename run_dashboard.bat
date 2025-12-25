@echo off
REM Script untuk menjalankan AI Bias Auditor di Windows
REM Double-click file ini untuk menjalankan dashboard

echo ========================================
echo   AI BIAS AUDITOR 2025
echo   Starting Dashboard...
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo [ERROR] Virtual environment tidak ditemukan!
    echo Silakan jalankan setup.bat terlebih dahulu.
    pause
    exit /b 1
)

REM Activate virtual environment
echo [1/3] Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

REM Check if data exists, if not generate
if not exist "data\raw\credit_applications.csv" (
    echo [2/3] Dataset tidak ditemukan. Generating...
    python src\data_generator.py
) else (
    echo [2/3] Dataset ditemukan. Skipping generation.
)

REM Run Streamlit dashboard
echo [3/3] Menjalankan dashboard...
echo.
echo Dashboard akan terbuka di browser Anda.
echo Tekan Ctrl+C untuk stop.
echo.
streamlit run dashboard\app.py

pause
