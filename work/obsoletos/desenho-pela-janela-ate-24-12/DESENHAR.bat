@echo off
title Stella - a mao de desenhista
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (where python >nul 2>nul && set "PY=python")
if not defined PY (echo  Nao achei o Python do Windows. Avise o Claudinho. & pause & exit /b 1)
%PY% -X utf8 "%~dp0desenha.py"
echo.
echo  Parou aqui. Avise o Claudinho: ele consegue ler o que aconteceu.
pause
