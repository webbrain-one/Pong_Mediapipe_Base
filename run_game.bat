@echo off
echo Checking Python installation...

python --version > nul 2>&1
if errorlevel 1 (
    echo Python is not installed! Please install Python from https://www.python.org/downloads/
    pause
    exit
)

echo Installing/Updating required packages...
python -m pip install -r requirements.txt

echo Starting the game...
echo Press ESC to quit the game
python pong_mediapipe.py

pause
