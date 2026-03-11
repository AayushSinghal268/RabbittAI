@echo off
echo 🚀 Sales Insight Automator - Quick Setup
echo ========================================
echo.

if exist .env (
    echo ⚠️  .env file already exists. Skipping creation.
) else (
    echo 📝 Creating .env file from template...
    copy .env.example .env
    echo ✅ .env file created. Please edit it with your credentials.
    echo.
)

docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed. Please install Docker first.
    echo    Visit: https://docs.docker.com/get-docker/
    pause
    exit /b 1
)

docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    echo    Visit: https://docs.docker.com/compose/install/
    pause
    exit /b 1
)

echo ✅ Docker and Docker Compose are installed
echo.

echo ⚠️  IMPORTANT: Before continuing, please edit the .env file with your credentials:
echo    - GEMINI_API_KEY (Get from: https://makersuite.google.com/app/apikey)
echo    - SMTP credentials (Gmail App Password recommended)
echo.
set /p REPLY="Have you configured the .env file? (y/n) "

if /i not "%REPLY%"=="y" (
    echo Please configure .env file and run this script again.
    pause
    exit /b 1
)

echo.
echo 🐳 Building and starting Docker containers...
echo.

docker-compose up --build -d

echo.
echo ✅ Setup complete!
echo.
echo 🌐 Access the application:
echo    Frontend:  http://localhost:3000
echo    Backend:   http://localhost:8000
echo    API Docs:  http://localhost:8000/docs
echo.
echo 📊 Test with the sample file: sales_q1_2026.csv
echo.
echo To view logs: docker-compose logs -f
echo To stop:      docker-compose down
echo.
pause
