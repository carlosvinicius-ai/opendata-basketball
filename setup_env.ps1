<#
.SYNOPSIS
    Automated environment setup script for Full Spectrum Player Value (FSPV).
.DESCRIPTION
    Creates Python virtual environment, installs PyTorch CPU, PyTorch Geometric,
    and project dependencies in editable mode, followed by health verification.
#>

$ErrorActionPreference = "Stop"

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Setting up FSPV Basketball Analytics Cup Environment..." -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

# 1. Check Python version
$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCmd) {
    Write-Error "Python not found in PATH. Please install Python 3.11 or 3.12."
}

# 2. Virtual Environment
if (-not (Test-Path "venv")) {
    Write-Host "[*] Creating virtual environment (venv)..." -ForegroundColor Yellow
    python -m venv venv
} else {
    Write-Host "[+] Existing venv found." -ForegroundColor Green
}

# 3. Activate venv
Write-Host "[*] Activating virtual environment..." -ForegroundColor Yellow
$venvPython = ".\venv\Scripts\python.exe"
$venvPip = ".\venv\Scripts\pip.exe"

# 4. Upgrade pip & build tools
Write-Host "[*] Upgrading pip, setuptools, wheel..." -ForegroundColor Yellow
& $venvPip install --upgrade pip setuptools wheel --quiet

# 5. Install PyTorch CPU first (ensures safe cross-platform wheel resolution)
Write-Host "[*] Installing PyTorch (CPU-safe build)..." -ForegroundColor Yellow
& $venvPip install torch --index-url https://download.pytorch.org/whl/cpu --quiet

# 6. Install project in editable mode with development dependencies
Write-Host "[*] Installing opendata-basketball package and dependencies..." -ForegroundColor Yellow
& $venvPip install -e ".[dev]" --quiet

# 7. Verify Environment & Data
Write-Host "[*] Running environment verification..." -ForegroundColor Yellow
& $venvPython scripts/verify_environment.py

Write-Host "[*] Checking data setup..." -ForegroundColor Yellow
& $venvPython scripts/setup_data.py

Write-Host "`n[+] Environment setup successfully completed!" -ForegroundColor Green
Write-Host "    To activate in PowerShell: .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host "    To run quick demo:        python main.py --demo" -ForegroundColor Cyan
