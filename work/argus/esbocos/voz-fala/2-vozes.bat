@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === Gerando as vozes de teste (Semp, Titan, Lulinet, Laulinet) ===
venv-voz\Scripts\python vozes.py %* > vozes-log.txt 2>&1
type vozes-log.txt
start "" "%~dp0saida\vozes"
pause
