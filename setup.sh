#!/bin/bash
# Script setup untuk AI Bias Auditor di macOS/Linux
# Buat executable: chmod +x setup.sh
# Jalankan: ./setup.sh

echo "========================================"
echo "  AI BIAS AUDITOR 2025"
echo "  Setup Script"
echo "========================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 tidak ditemukan!"
    echo "Silakan install Python 3.8+ terlebih dahulu."
    exit 1
fi

echo "[1/4] Python ditemukan!"
python3 --version

# Create virtual environment
echo ""
echo "[2/4] Membuat virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo ""
echo "[3/4] Mengaktifkan virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "[4/4] Installing dependencies..."
echo "Ini mungkin memakan waktu beberapa menit..."
pip install --upgrade pip
pip install -r requirements.txt

# Success message
echo ""
echo "========================================"
echo "  SETUP BERHASIL!"
echo "========================================"
echo ""
echo "Untuk menjalankan dashboard:"
echo "  1. Jalankan: ./run_dashboard.sh"
echo "  Atau"
echo "  2. Manual:"
echo "     source venv/bin/activate"
echo "     streamlit run dashboard/app.py"
echo ""

# Make run script executable
chmod +x run_dashboard.sh
echo "run_dashboard.sh sudah dibuat executable."
echo ""
