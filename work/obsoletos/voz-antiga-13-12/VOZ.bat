@echo off
chcp 65001 >nul
rem a VOZ do Argus roda o VOZ.py do projeto (no Ubuntu), que pergunta os enderecos a casa (D:\Stella): nenhuma copia solta no D:
for /f "delims=" %%v in ('wsl -d Ubuntu -- bash -lc "wslpath -w ~/lafouch/work/stella/ferramentas/voz/pc/VOZ.py"') do set "VOZPY=%%v"
"D:\Backup LaFouch Voices\LaFouch-voz\venv-voz\Scripts\python.exe" "%VOZPY%"
pause
