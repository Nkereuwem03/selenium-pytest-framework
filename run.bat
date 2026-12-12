@echo off
setlocal
cd /d "%~dp0"

set "ACTIVATE="
if exist ".venv\Scripts\activate.bat" set "ACTIVATE=.venv\Scripts\activate.bat"
if not defined ACTIVATE if exist "venv\Scripts\activate.bat" set "ACTIVATE=venv\Scripts\activate.bat"

if not defined ACTIVATE (
    echo ERROR: No virtual environment was found.
    echo Create one with: py -m venv .venv
    echo Install dependencies with: .venv\Scripts\python.exe -m pip install -r requirements.txt
    set "TEST_EXIT_CODE=1"
    goto :finish
)

call "%ACTIVATE%"
python -m pytest -s -v --html=reports\reports.html %*
set "TEST_EXIT_CODE=%ERRORLEVEL%"

:finish
exit /b %TEST_EXIT_CODE%