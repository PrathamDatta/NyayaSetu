@echo off
cd /d "%~dp0"
where py >nul 2>nul && (py -3 -X utf8 start.py) || (python -X utf8 start.py)
pause
