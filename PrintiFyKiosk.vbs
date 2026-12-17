Set WshShell = CreateObject("WScript.Shell")

WshShell.CurrentDirectory = "C:\Users\emman\Documents\self-service-printer-kiosk"

WshShell.Run "cmd /c call .venv\Scripts\activate.bat && python -m app.main", 0, False