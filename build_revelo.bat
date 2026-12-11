@echo off
REM Builds Revelo.exe (a single file users can download and run, no Python needed)
py -m pip install --upgrade pyinstaller
py -m PyInstaller --onefile --noconsole --name Revelo revelo.py
echo.
echo Done. Your app is in the "dist" folder: dist\Revelo.exe
pause
