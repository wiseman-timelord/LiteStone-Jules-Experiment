@echo off

:menu
cls
echo ===============================
echo   LiteStone Tree Document Editor
echo ===============================
echo 1. Run Installer
echo 2. Run Program
echo 3. Exit
echo ===============================
set /p choice="Enter your choice [1-3]: "

if "%choice%"=="1" goto installer
if "%choice%"=="2" goto program
if "%choice%"=="3" goto exit_script
goto invalid_choice

:installer
echo Running installer...
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo python is not installed or not in PATH. Please install Python 3.11+ and try again.
) else (
    python installer.py -windows
)
pause
goto menu

:program
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment and starting program...
    call venv\Scripts\activate.bat
    python launcher.py -windows
    call venv\Scripts\deactivate.bat
    echo Program closed. Returning to menu.
) else (
    echo Virtual environment not found. Please run the installer first (Option 1).
)
pause
goto menu

:invalid_choice
echo Invalid choice. Please enter a number between 1 and 3.
pause
goto menu

:exit_script
echo Exiting.
exit /b
