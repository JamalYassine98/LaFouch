#!/usr/bin/env python3
"""A porta da Mesa para as sessões (dono 05/12 20:56: chamar é MANUAL — o dono diz "vem").

  python3 tools/mesa.py chave <SESSÃO>         gera a chave da sessão (uma vez) e mostra a impressão digital
  python3 tools/mesa.py entra <SESSÃO> <chave> [roteiro.json | -]
        entra na mesa aberta: a NUVEM (mesaEntra) confere a chave, a mesa aberta e se o dono te marcou, e devolve o código
        da sala SÓ para ti; daí segue a porta de sempre do laboratório (ao_vivo.py --sessao), sem o código passar pelo chat

A CHAVE nunca vai para o projeto, o chat, um arquivo ou um recado (o repositório é público): ela mora só no
"Cofre da Mesa — <SESSÃO>" da própria sessão (uma tarefa agendada que nunca toca antes de um ano).
Só a IMPRESSÃO DIGITAL (sha256) vai à NUVEM, por recado.
"""
import hashlib, json, os, secrets, subprocess, sys, urllib.error, urllib.request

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


FUNCOES = os.environ.get('MESA_FUNCOES', 'https://southamerica-east1-lafouch-teste.cloudfunctions.net')   # SÓ o projeto de teste
AO_VIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work', 'stella', 'robos', 'argus', 'setor_app', 'ao_vivo.py')
MOTIVO = {'sem-mesa': 'não há mesa aberta para você (o dono não abriu ou não te marcou) — nada a fazer',
          'chave': 'a chave não confere (o Cofre é o desta sessão?)', 'bloqueado': 'muitas tentativas erradas — espere 10 min',
          'so-teste': 'isso só existe no projeto de teste', 'sessao': 'sessão fora da lista'}


def pede_codigo(s, k):
    """mesaEntra (NUVEM, ramo nuvem/f127): POST {sessao, chave} → 200 {ok, sessao, codigo, vence} · 4xx {motivo}"""
    r = urllib.request.Request(FUNCOES.rstrip('/') + '/mesaEntra', data=json.dumps({'sessao': s, 'chave': k}).encode(),
                               headers={'Content-Type': 'application/json'}, method='POST')
    try:
        d = json.loads(urllib.request.urlopen(r, timeout=20).read() or b'{}')
    except urllib.error.HTTPError as e:
        try: m = json.loads(e.read() or b'{}').get('motivo', '')
        except Exception: m = ''
        sys.exit('não entrou: ' + MOTIVO.get(m, 'erro %d' % e.code))
    except urllib.error.URLError:
        sys.exit('não entrou: a mesaEntra não respondeu (a NUVEM já publicou?)')
    c = str(d.get('codigo', ''))
    if not (d.get('ok') and len(c) == 6 and c.isdigit() and d.get('sessao') == s): sys.exit('não entrou: resposta estranha da NUVEM')
    return c


def entra(nome, k, resto=()):
    s = sessao(nome)
    if not k or len(k) < 20:
        sys.exit('falta a chave: ela está no teu "Cofre da Mesa — ' + s + '"')
    c = pede_codigo(s, k)
    print('mesa aberta: entrando como ' + s + ' (código só nesta máquina, não vai para o chat)')
    # a porta de sempre do laboratório (regra 1c): o mesmo ao_vivo.py, agora com o código que a NUVEM deu só a esta sessão
    sys.exit(subprocess.call([sys.executable, AO_VIVO, c, '--sessao', s] + list(resto)))


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == 'chave':
        chave(a[1])
    elif len(a) in (3, 4) and a[0] == 'entra':
        entra(a[1], a[2], a[3:])
    else:
        print(__doc__)
        sys.exit(1)
