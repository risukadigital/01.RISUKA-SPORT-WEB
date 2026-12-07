
@echo off
cd /d "D:\17. PROGRAMER FZ\WEB SAJA\01.RISUKA SPORT WEB"

start "RISUKA SPORT SERVER" /min cmd /c "python app.py"

timeout /t 3 /nobreak >nul

start "" "http://127.0.0.1:5000/"

exit
