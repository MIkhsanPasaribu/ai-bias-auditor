#!/bin/bash
# Script untuk menjalankan AI Bias Auditor di macOS/Linux
# Buat executable: chmod +x run_dashboard.sh
# Jalankan: ./run_dashboard.sh

echo "========================================"
echo "  AI BIAS AUDITOR 2025"
echo "  Starting Dashboard..."
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[ERROR] Virtual environment tidak ditemukan!"
    echo "Silakan jalankan ./setup.sh terlebih dahulu."
    exit 1
fi

# Activate virtual environment
echo "[1/3] Mengaktifkan virtual environment..."
source venv/bin/activate

# Check if data exists, if not generate
if [ ! -f "data/raw/credit_applications.csv" ]; then
    echo "[2/3] Dataset tidak ditemukan. Generating..."
    python src/data_generator.py
else
    echo "[2/3] Dataset ditemukan. Skipping generation."
fi

# Run Streamlit dashboard
echo "[3/3] Menjalankan dashboard..."
echo ""
echo "Dashboard akan terbuka di browser Anda."
echo "Tekan Ctrl+C untuk stop."
echo ""
streamlit run dashboard/app.py
