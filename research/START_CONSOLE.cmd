@echo off
setlocal
cd /d "%~dp0"
where python >nul 2>&1 || (echo Python 3.11 required & exit /b 1)
python -c "import urllib.request; print(urllib.request.build_opener(urllib.request.ProxyHandler({})).open('http://127.0.0.1:8080/health',timeout=3).read().decode())" || (echo Start the local llama.cpp server on port 8080 first. & exit /b 1)
set PYTHONUTF8=1
python ofc_console.py
exit /b %errorlevel%
