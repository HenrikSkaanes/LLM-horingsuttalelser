# PDF Analyzer - Setup Script
# Run this script to set up your environment

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "PDF Analyzer - Setup Script" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "Found: $pythonVersion" -ForegroundColor Green
Write-Host ""

# Create virtual environment (optional)
Write-Host "Do you want to create a virtual environment? (y/n): " -ForegroundColor Yellow -NoNewline
$createVenv = Read-Host

if ($createVenv -eq "y" -or $createVenv -eq "Y") {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
    Write-Host ""
    Write-Host "To activate it, run: .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
    Write-Host ""
}

# Install dependencies
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
Write-Host "✓ Dependencies installed" -ForegroundColor Green
Write-Host ""

# Check for .env file
if (-Not (Test-Path ".env")) {
    Write-Host "Creating .env file from template..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
    Write-Host "✓ .env file created" -ForegroundColor Green
    Write-Host ""
    Write-Host "⚠️  IMPORTANT: Please edit .env and add your Azure credentials!" -ForegroundColor Red
    Write-Host ""
} else {
    Write-Host "✓ .env file already exists" -ForegroundColor Green
    Write-Host ""
}

# Create extracted_documents directory
if (-Not (Test-Path "extracted_documents")) {
    Write-Host "Creating extracted_documents directory..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path "extracted_documents" | Out-Null
    Write-Host "✓ Directory created" -ForegroundColor Green
    Write-Host ""
}

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Edit .env with your Azure credentials" -ForegroundColor White
Write-Host "2. Run: streamlit run streamlit_app.py" -ForegroundColor White
Write-Host ""
Write-Host "For help, see README.md" -ForegroundColor Cyan
Write-Host ""
