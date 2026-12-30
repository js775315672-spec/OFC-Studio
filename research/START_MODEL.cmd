@echo off
setlocal
if "%~2"=="" (echo Usage: START_MODEL.cmd llama-server.exe model.gguf & exit /b 2)
if not exist "%~1" (echo Missing llama-server executable & exit /b 2)
if not exist "%~2" (echo Missing GGUF model & exit /b 2)
"%~1" -m "%~2" -ngl 0 -t 2 -c 8192 --host 127.0.0.1 --port 8080 --alias qwen3-local
exit /b %errorlevel%
