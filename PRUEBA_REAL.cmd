@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (py -3 EJECUTAR_PRUEBA_REAL.py) else (python EJECUTAR_PRUEBA_REAL.py)
pause
