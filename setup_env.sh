#!/usr/bin/env bash
# Automated environment setup script for Full Spectrum Player Value (FSPV) on Linux / macOS.
set -e

echo "============================================================"
echo "Setting up FSPV Basketball Analytics Cup Environment..."
echo "============================================================"

# 1. Virtual Environment
if [ ! -d "venv" ]; then
    echo "[*] Creating virtual environment (venv)..."
    python3 -m venv venv
else
    echo "[+] Existing venv found."
fi

# 2. Activate venv
source venv/bin/activate

# 3. Upgrade pip & build tools
echo "[*] Upgrading pip, setuptools, wheel..."
pip install --upgrade pip setuptools wheel --quiet

# 4. Install PyTorch CPU first (clean wheel resolution across platforms)
echo "[*] Installing PyTorch (CPU-safe build)..."
pip install torch --index-url https://download.pytorch.org/whl/cpu --quiet

# 5. Install project in editable mode
echo "[*] Installing opendata-basketball package and dependencies..."
pip install -e ".[dev]" --quiet

# 6. Verify Environment & Data
echo "[*] Running environment verification..."
python scripts/verify_environment.py

echo "[*] Checking data setup..."
python scripts/setup_data.py

echo ""
echo "[+] Environment setup successfully completed!"
echo "    To activate: source venv/bin/activate"
echo "    To run quick demo: python main.py --demo"
