@echo off
rem Start a city dashboard on Windows, e.g.:  start_city.bat tallinn   ->  http://127.0.0.1:8050
rem Uses the Python environment .venv in the folder that holds this repository and the SD model side by side
rem (created by knowing-sd-vienna\dashboard\setup_windows.ps1, or by hand as described in README.md).
rem Optional before starting: set DASH_PORT=8051, set DASH_LANG=en, set KNOWING_SD_MODEL=D:\path\to\knowing-integrated-sd-model
setlocal
set "HERE=%~dp0"
set "ROOT=%HERE%.."
set "CITY=%~1"
if "%CITY%"=="" set "CITY=tallinn"
if not exist "%HERE%cities\%CITY%\dashboard.yaml" (
  echo City "%CITY%" not found: %HERE%cities\%CITY%\dashboard.yaml
  pause
  exit /b 1
)
if not exist "%ROOT%\.venv\Scripts\python.exe" (
  echo Python environment %ROOT%\.venv not found. Run the set-up first ^(README.md^).
  pause
  exit /b 1
)
"%ROOT%\.venv\Scripts\python.exe" -c "import pandas, scipy, dash, plotly, regsim, knowing_dash" 2>nul
if errorlevel 1 (
  echo The packages are missing in %ROOT%\.venv. Run the set-up first ^(README.md^).
  pause
  exit /b 1
)
if not defined DASH_PORT set "DASH_PORT=8050"
cd /d "%HERE%"
echo Starting the %CITY% dashboard (loading the model takes a few seconds) ...
start "" cmd /c "timeout /t 8 >nul & start http://127.0.0.1:%DASH_PORT%"
"%ROOT%\.venv\Scripts\python.exe" -m knowing_dash.app "cities\%CITY%\dashboard.yaml"
pause
