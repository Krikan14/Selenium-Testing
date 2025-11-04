@echo off
echo ========================================
echo Selenium Automation Test Runner
echo ========================================
echo.

REM Check if virtual environment exists
if exist venv\Scripts\activate.bat (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Virtual environment not found. Using system Python.
    echo.
)

REM Check if dependencies are installed
python -c "import selenium" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

echo Running tests...
echo.
pytest %*

echo.
echo ========================================
echo Tests completed!
echo Check reports/report.html for results
echo ========================================
pause

