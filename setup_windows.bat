@echo off
echo Creating virtual environment...
py -m venv .venv
call .venv\Scripts\activate
echo Installing project dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Setup complete. Run run_windows.bat to start the project.
pause
