@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist venv-voz\Scripts\python.exe (echo.& echo AINDA NAO INSTALADO: feche esta janela e rode 1-instalar.bat ate aparecer "Terminou".& echo.& pause & exit /b)
echo === Gerando as vozes de teste (Semp, Titan, Lulinet, Laulinet) ===
venv-voz\Scripts\python vozes.py %* > vozes-log.txt 2>&1
type vozes-log.txt
if exist "%~dp0saida\vozes" start "" "%~dp0saida\vozes"
pause
