@echo off
rem runs walk.py at idle priority; safe to start again
set PATH=C:\Program Files\Git\usr\bin;%PATH%
cd /d C:\Users\nathan\Source\out-tailfac
venv\Scripts\python.exe -u walk.py >> walk.log 2>&1
