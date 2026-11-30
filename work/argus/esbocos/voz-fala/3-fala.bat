@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist venv-fala\Scripts\python.exe (echo.& echo AINDA NAO INSTALADO: feche esta janela e rode 1-instalar.bat ate aparecer "Terminou".& echo.& pause & exit /b)
echo === Boca falando. Ex.: 3-fala.bat semp=B titan=A (sem nada = todas A) ===
venv-fala\Scripts\python fala.py %* > fala-log.txt 2>&1
type fala-log.txt
if exist "%~dp0saida\fala" start "" "%~dp0saida\fala"
pause
