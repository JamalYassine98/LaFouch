@echo off
chcp 65001 >nul
title Instalar o Argus de plantao
rem ARGUS - instalador do plantao (Fase A5, aprovada pelo dono 02/12 00:59). Dois cliques: instala o Argus novo no Ubuntu (WSL),
rem poe o icone ao lado do relogio e faz ele ligar junto com o Windows (pasta Inicializar). Nao pede nenhuma senha nem chave.
set "AQUI=%~dp0"
rem a caixa de entrada e a Central do PC: o endereco vem da casa da Stella (casa.py, um lugar so: D:\LaFouch\Stella\central)
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (where python >nul 2>nul && set "PY=python")
if not defined PY (echo  Nao achei o Python do Windows. Tire um print e mande para o Claude. & pause & exit /b 1)
for /f "delims=" %%c in ('%PY% "%AQUI%..\casa.py" pc_central') do set "CAIXA=%%c"
if not defined CAIXA (echo  A casa da Stella nao respondeu. Tire um print e mande para o Claude. & pause & exit /b 1)
echo.
echo  Instalando o Argus de plantao... (uns 5 a 10 minutos na primeira vez)
echo.
rem acha o Ubuntu pelo proprio usuario dele (o mesmo "wsl -d Ubuntu -- whoami" que responde no PowerShell)
set "UU="
for /f "delims=" %%u in ('wsl -d Ubuntu -- whoami 2^>nul') do set "UU=%%u"
if not defined UU (echo  O Ubuntu do WSL nao respondeu. Tire um print desta janela e mande para o Claude. & pause & exit /b 1)
echo  Ubuntu encontrado (usuario %UU%).
for /f "delims=" %%p in ('wsl -d Ubuntu -- wslpath -a "%AQUI:~0,-1%"') do set "PAC=%%p"
for /f "delims=" %%c in ('wsl -d Ubuntu -- wslpath -a "%CAIXA%"') do set "CXW=%%c"
if not exist "%CAIXA%" mkdir "%CAIXA%"
wsl -d Ubuntu -u root -- bash "%PAC%/instalar_wsl.sh" "%UU%" "%PAC%" "%CXW%"
if errorlevel 1 (echo. & echo  Algo falhou acima. Tire um print e mande para o Claude. & pause & exit /b 1)
rem o icone (um programa Python comum; sem PowerShell e sem mudar variaveis do Windows - o jeito antigo foi barrado pelo antivirus)
echo  Instalando as pecas do icone (pystray e Pillow)...
%PY% -m pip install --user -q pystray pillow
if errorlevel 1 (echo  A instalacao das pecas do icone falhou. Tire um print e mande para o Claude. & pause & exit /b 1)
%PY% "%AQUI%stella.pyw" instalar
if errorlevel 1 (echo  O icone nao foi instalado. Tire um print e mande para o Claude. & pause & exit /b 1)
for /f "delims=" %%w in ('%PY% -c "import sys,os;print(os.path.join(os.path.dirname(sys.executable),'pythonw.exe'))"') do set "PYW=%%w"
start "" "%PYW%" "%LOCALAPPDATA%\Stella\stella.pyw"
echo.
echo  PRONTO! O icone do Argus (um escudo) apareceu ao lado do relogio.
echo  Clique com o botao direito nele para Pausar, Continuar ou Conferir o app agora.
echo.
pause
