@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === Boca falando. Ex.: 3-fala.bat semp=B titan=A (sem nada = todas A) ===
venv-fala\Scripts\python fala.py %* > fala-log.txt 2>&1
type fala-log.txt
start "" "%~dp0saida\fala"
pause
