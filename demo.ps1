# Demo launcher script for Windows PowerShell
# Usage: .\demo.ps1

Write-Host "=== LinkedIn Job Market Data Platform ===" -ForegroundColor Cyan
Write-Host ""

# Check Python
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Error: Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}

Write-Host "Python:" (python --version) -ForegroundColor Green

# Show menu
Write-Host ""
Write-Host "Select an option:" -ForegroundColor Yellow
Write-Host "1. Open Report (report.html)"
Write-Host "2. Start Docker services (docker-compose up -d)"
Write-Host "3. Run demo orchestrator (scripts/run_demo.py)"
Write-Host "4. Generate analysis charts (examples/analysis_example.py)"
Write-Host "5. View project guide (PROJECT.md)"
Write-Host "6. Exit"
Write-Host ""

$choice = Read-Host "Enter your choice (1-6)"

switch ($choice) {
    "1" {
        Write-Host "Opening report.html..." -ForegroundColor Cyan
        if (Test-Path "report.html") {
            & "report.html"
        } else {
            Write-Host "Error: report.html not found" -ForegroundColor Red
        }
    }
    "2" {
        Write-Host "Starting Docker services..." -ForegroundColor Cyan
        docker-compose up -d
        Write-Host "Services started. Check http://localhost:3001 (Dagster), http://localhost:3000 (Metabase)" -ForegroundColor Green
    }
    "3" {
        Write-Host "Running demo orchestrator..." -ForegroundColor Cyan
        python scripts/run_demo.py
    }
    "4" {
        Write-Host "Generating analysis charts..." -ForegroundColor Cyan
        python examples/analysis_example.py
        Write-Host "Charts saved to examples/output/" -ForegroundColor Green
    }
    "5" {
        Write-Host "Opening PROJECT.md..." -ForegroundColor Cyan
        if (Test-Path "PROJECT.md") {
            notepad PROJECT.md
        } else {
            Write-Host "Error: PROJECT.md not found" -ForegroundColor Red
        }
    }
    "6" {
        Write-Host "Goodbye!" -ForegroundColor Cyan
        exit 0
    }
    default {
        Write-Host "Invalid choice. Please try again." -ForegroundColor Red
    }
}
