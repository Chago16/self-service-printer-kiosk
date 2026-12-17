@echo off
cd /d "C:\Users\emman\Documents\self-service-printer-kiosk"

call ".venv\Scripts\activate.bat"

python -m app.main

pause