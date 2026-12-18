@echo off
setlocal
cd /d "%~dp0"

set PY=py
where py >nul 2>nul
if errorlevel 1 set PY=python

%PY% --version
if errorlevel 1 (
  echo Python 3 is required. Install Python 3.10 or newer, then run this file again.
  pause
  exit /b 1
)

%PY% -m pip install --upgrade pip
if errorlevel 1 goto :err
%PY% -m pip install -r requirements-build.txt
if errorlevel 1 goto :err

%PY% -m PyInstaller --noconfirm --clean --noconsole --onefile --name ImporterDashboard --icon icon.ico --add-data "index.html;." dashboard_server.py
if errorlevel 1 goto :err

copy /Y "dist\ImporterDashboard.exe" "ImporterDashboard.exe" >nul
if errorlevel 1 goto :err

echo.
echo Build complete.
echo Keep ImporterDashboard.exe and Shopify_Theme_Data_Importer.exe together.
pause
exit /b 0

:err
echo.
echo Build failed. Review the error above.
pause
exit /b 1
