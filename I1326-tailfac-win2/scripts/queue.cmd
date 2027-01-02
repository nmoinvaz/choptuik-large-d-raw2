@echo off
rem runs queue.py at idle priority; safe to start again
set PATH=C:\Program Files\Git\usr\bin;%PATH%
cd /d C:\Users\nathan\Source\out-tailfac
venv\Scripts\python.exe -u queue.py >> queue.log 2>&1
