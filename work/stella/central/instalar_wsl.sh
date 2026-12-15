#!/bin/bash
# ARGUS · instalação do plantão DENTRO do Ubuntu (WSL) do PC do dono — o instalar-argus.bat chama isto como root.
#   $1 = o usuário do Ubuntu (dono da pasta ~/lafouch) · $2 = a pasta do Windows onde está o pacote (argus-novo.tar.gz)
#   $3 = a Central do PC vista do Ubuntu (casa.pc_central(): /mnt/d/LaFouch/Stella/central)
set -e
U="$1"; PAC="$2"; CX="$3"; CASA=$(getent passwd "$U" | cut -d: -f6)
echo "== 1/5 programas do Ubuntu (git, python, node, letras)"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq git python3 python3-pip python3-venv nodejs npm psmisc fonts-inter fonts-roboto fonts-liberation fonts-dejavu-core >/dev/null
echo "== 2/5 o projeto LaFouch (do GitHub, só leitura)"
# um download interrompido deixa o projeto pela metade (sem commit nenhum): começa de novo do zero
if [ -d "$CASA/lafouch" ] && ! sudo -u "$U" git -C "$CASA/lafouch" rev-parse -q --verify HEAD >/dev/null 2>&1; then echo "   (o download anterior ficou pela metade: recomeçando)"; rm -rf "$CASA/lafouch"; fi
if [ ! -d "$CASA/lafouch/.git" ]; then sudo -u "$U" git clone -q https://github.com/JamalYassine98/LaFouch.git "$CASA/lafouch"; else sudo -u "$U" git -C "$CASA/lafouch" fetch -q --all; fi
echo "== 3/5 o Argus NOVO por cima (o pacote desta noite, ainda sem push)"
sudo -u "$U" tar -xzf "$PAC/argus-novo.tar.gz" -C "$CASA/lafouch"
echo "== 4/5 as peças do Argus (navegador de teste e bibliotecas)"
sudo -u "$U" python3 -m venv "$CASA/.argus/venv"
sudo -u "$U" "$CASA/.argus/venv/bin/pip" install -q playwright pillow websocket-client
"$CASA/.argus/venv/bin/python" -m playwright install-deps chromium >/dev/null
sudo -u "$U" "$CASA/.argus/venv/bin/python" -m playwright install chromium >/dev/null
echo "== 5/5 a caixa de entrada e a prova rápida do plantão"
mkdir -p "$CX"/{pedidos,resultados,feitos}; sudo -u "$U" mkdir -p "$CASA/.argus"
[ -f "$CASA/.argus/plantao.json" ] || echo '{}' | sudo -u "$U" tee "$CASA/.argus/plantao.json" >/dev/null   # a caixa não mora aqui: vem da casa.py
cd "$CASA/lafouch" && sudo -u "$U" env PATH="$CASA/.argus/venv/bin:$PATH" python3 work/stella/robos/argus/provas/parteA2_fila.py | tail -3
echo "PRONTO: o Argus de plantão está instalado no Ubuntu."
