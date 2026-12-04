@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    py -3.12 -m venv .venv
    if errorlevel 1 goto :gagal
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :gagal
".venv\Scripts\python.exe" -m streamlit run deployment\app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
if errorlevel 1 goto :gagal
exit /b 0
:gagal
echo Periksa instalasi Python 3.12 dan akses internet untuk instalasi paket.
pause
exit /b 1
