Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force

# Helper function to halt execution immediately on failure
function Check-LastCommand ($taskName) {
    if (-not $?) {
        Write-Host "`n❌ ERROR: $taskName failed! Stopping script execution." -ForegroundColor Red
        Exit-Provisioning
    }
}

function Exit-Provisioning {
    Write-Host "`n🏁 Startup sequence aborted." -ForegroundColor Magenta
    Pause
    Exit
}

Write-Host "🚀 Checking development environment..." -ForegroundColor Cyan

# 1. Check and Install Pip / Python
if (Get-Command pip -ErrorAction SilentlyContinue) {
    Write-Host "✅ pip is already installed." -ForegroundColor Green
} else {
    Write-Host "❌ pip not found! Attempting to bootstrap..." -ForegroundColor Yellow
    python -m ensurepip --default-pip
    
     if (-not $?) {
        Write-Host "⚠️ Python ecosystem missing. Deploying uncorrupted Winget installation system..." -ForegroundColor DarkYellow
        # Winget utilizes canonical hashes to safeguard installers against corruption
        winget install Python.Python.3.12 --silent --accept-package-agreements --accept-source-agreements
        Check-LastCommand "Winget Python Auto-Provisioning"
        
        # Reload Environment Strings
        $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    }
}

# 2. Check and Install Node.js / npm
if (Get-Command npm -ErrorAction SilentlyContinue) {
    Write-Host "✅ Node Package Manager (npm) engine found." -ForegroundColor Green
} else {
    Write-Host "❌ npm execution variable missing. Installing Node LTS via winget..." -ForegroundColor Yellow
    
    # Winget pulls the verified, safe production installation package automatically
    winget install OpenJS.NodeJS.LTS --silent --accept-package-agreements --accept-source-agreements
    Check-LastCommand "Winget Node.js Auto-Provisioning"
    
    # Force PowerShell to instantly reload the system Path so it sees the new 'npm' command
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    Write-Host "✅ Node.js and npm successfully injected into system environment variables!" -ForegroundColor Green
}

Write-Host "`n🚀 Environment verified. Proceeding to project setup..." -ForegroundColor Cyan

# 3. Update Python Backend Dependencies
Write-Host "`n📦 Installing Python pip packages..." -ForegroundColor Yellow
if (Test-Path .\backend) {
    cd backend
    pip install -r requirements.txt
    Check-LastCommand "pip install"
    cd ..
} else {
    Write-Host "❌ Error: 'backend' directory not found." -ForegroundColor Red
    Exit-Provisioning
}

# 4. Update Node.js Frontend Dependencies
Write-Host "`n📦 Installing Frontend npm packages..." -ForegroundColor Yellow
if (Test-Path .\frontend) {
    cd frontend
    npm install
    Check-LastCommand "npm install"
    cd ..
} else {
    Write-Host "❌ Error: 'frontend' directory not found." -ForegroundColor Red
    Exit-Provisioning
}

# 5. Launching Servers (Runs continuously in new separate windows)
Write-Host "`n🔥 Launching Servers in separate windows..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; uvicorn main:app --reload --host 0.0.0.0 --port 8000"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm run dev"

Write-Host "`n✅ Script complete. Both servers are booting up!" -ForegroundColor Cyan
