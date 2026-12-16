@echo off
cd /d "%~dp0"

start "Server" cmd /k "python server.py"
timeout /t 1 /nobreak > nul
start "Client" cmd /k "python client.py"
