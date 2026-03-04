@echo off
set /p ANTHROPIC_API_KEY="Enter your Anthropic API key: "
set ANTHROPIC_API_KEY=%ANTHROPIC_API_KEY%
set PYTHONUTF8=1
C:\Users\kiwi4\AppData\Local\Programs\Python\Python313\python.exe "%~dp0chat.py"
pause
