@echo off
title PlayBook Library
cd /d "%~dp0"
echo Starting PlayBook Library Offline Server...
start "" http://localhost:3000
python server.py 3000
pause
