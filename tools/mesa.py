#!/usr/bin/env python3
"""A porta da Mesa para as sessões (dono 05/12 20:56: chamar é MANUAL — o dono diz "vem").

  python3 tools/mesa.py chave <SESSÃO>         gera a chave da sessão (uma vez) e mostra a impressão digital
  python3 tools/mesa.py entra <SESSÃO> <chave>  entra na mesa aberta (depois que a NUVEM publicar a mesaEntra)

A CHAVE nunca vai para o projeto, o chat, um arquivo ou um recado (o repositório é público): ela mora só no
"Cofre da Mesa — <SESSÃO>" da própria sessão (uma tarefa agendada que nunca toca antes de um ano).
Só a IMPRESSÃO DIGITAL (sha256) vai à NUVEM, por recado.
"""
import hashlib, secrets, sys

SESSOES = ('APP', 'ESBOCO', 'NUVEM', 'SITE', 'PC')


def digital(chave):
    return hashlib.sha256(chave.encode()).hexdigest()


def sessao(nome):
    s = (nome or '').strip().upper()
    if s not in SESSOES:
        sys.exit('sessão desconhecida: use ' + ', '.join(SESSOES))
    return s


def chave(nome):
    s = sessao(nome)
    k = secrets.token_urlsafe(32)
    print(f'CHAVE de {s} (só para o teu Cofre; nunca no projeto, chat, arquivo ou recado):\n  {k}')
    print(f'IMPRESSÃO DIGITAL de {s} (esta sim vai à NUVEM por recado):\n  {digital(k)}')


def entra(nome, k):
    s = sessao(nome)
    if not k or len(k) < 20:
        sys.exit('falta a chave: ela está no teu "Cofre da Mesa — ' + s + '"')
    # O resto (chamar a mesaEntra da NUVEM → código da sala → o aparelho da sessão entra por window.__lfMesa.entra
    # e pede a sincronização) entra quando a NUVEM publicar a mesaEntra no teste.
    sys.exit('a mesaEntra da NUVEM ainda não está no ar: não há como entrar ainda (a chave confere: ' + digital(k)[:12] + '…)')


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == 'chave':
        chave(a[1])
    elif len(a) == 3 and a[0] == 'entra':
        entra(a[1], a[2])
    else:
        print(__doc__)
        sys.exit(1)
