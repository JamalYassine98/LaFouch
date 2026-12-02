@echo off
chcp 65001 >nul
title Instalar o Argus de plantao
rem ARGUS - instalador do plantao (Fase A5, aprovada pelo dono 02/12 00:59). Dois cliques: instala o Argus novo no Ubuntu (WSL),
rem poe o icone ao lado do relogio e faz ele ligar junto com o Windows. Nao pede nenhuma senha nem chave.
set "AQUI=%~dp0"
rem a caixa de entrada mora no D (o C do dono e apertado; os relatorios tem fotos e videos)
set "CAIXA=D:\Argus\caixa"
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
rem as chaves de IA (guardadas so neste PC) passam para o Ubuntu sem sair dele
setx WSLENV "GROQ_API_KEY/u:ANTHROPIC_API_KEY/u" >nul
rem o icone: copiado para a pasta do Argus e posto na inicializacao do Windows
if not exist "%LOCALAPPDATA%\Argus" mkdir "%LOCALAPPDATA%\Argus"
copy /y "%AQUI%icone.ps1" "%LOCALAPPDATA%\Argus\icone.ps1" >nul
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\Argus.lnk'); $s.TargetPath='powershell.exe'; $s.Arguments='-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File \"%LOCALAPPDATA%\Argus\icone.ps1\"'; $s.WindowStyle=7; $s.Save()"
start "" powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "%LOCALAPPDATA%\Argus\icone.ps1"
echo.
echo  PRONTO! O icone do Argus (um escudo) apareceu ao lado do relogio.
echo  Clique com o botao direito nele para Pausar, Continuar ou Conferir o app agora.
echo.
pause
