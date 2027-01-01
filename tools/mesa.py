#!/usr/bin/env python3
"""A MESA, DO LADO DO CLAUDINHO: o dono a abre no celular, ele entra com a chave que só ele tem, e os dois testam juntos, pelo chat.

    mesa.py entra   CLAUDINHO [<chave> | -] [roteiro.json | -]    entra na mesa aberta (sem a chave, ou com "-": lê a do ambiente, ou a do Windows do PC)
    mesa.py escuta  CLAUDINHO [segundos]                          espera, sem gastar nada, até o dono falar com ele; mostra só o que é novo, e termina
    mesa.py ultimas CLAUDINHO [n]                                 as últimas falas
    mesa.py diz     CLAUDINHO "texto" | -                         fala na mesa (o balão no celular do dono)
    mesa.py chave   CLAUDINHO                                     faz uma chave nova, e mostra a impressão digital dela

A CHAVE DA MESA nunca vai para o projeto, o chat ou um arquivo: mora só no "Cofre da Mesa — CLAUDINHO". À nuvem de teste vai a impressão digital dela
(functions/mesa.js), e é a nuvem que confere a chave e devolve o código da sala, só para ele. Quem entende que a fala do dono é para o Claudinho é o
Intelecto: o corpo do Argus a traz para cá com o nome dele na frente (central/vigia.ao_claudinho), e é isso que a escuta ouve.
A sala em si, com o crachá e as ordens ao celular, é o cerebro/maos/sala_do_app.py. São duas caixas da página "O CLAUDINHO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import hashlib, json, os, secrets, subprocess, time, urllib.error, urllib.request
import no_windows, sala_do_app

FUNCOES = os.environ.get('MESA_FUNCOES') or 'https://southamerica-east1-lafouch-teste.cloudfunctions.net'     # só o projeto de teste
MOTIVO = {'sem-mesa': 'não há mesa aberta para você (o dono não abriu, ou não te marcou) — nada a fazer', 'chave': 'a chave não confere (o Cofre é o desta sessão?)',
          'bloqueado': 'muitas tentativas erradas — espere 10 min', 'so-teste': 'isso só existe no projeto de teste', 'sessao': 'sessão fora da lista'}


def eu(nome):
    if str(nome or '').strip().upper() != casa.SESSAO: sys.exit('nesta mesa só entra o %s' % casa.SESSAO)
    return casa.SESSAO


# ── A CHAVE DA MESA ─────────────────────────────────────────────────────────────────────────────

def chave(nome):
    k = secrets.token_urlsafe(32)
    print('CHAVE de %s (só para o teu Cofre; nunca no projeto, no chat ou num arquivo):\n  %s' % (eu(nome), k))
    print('IMPRESSÃO DIGITAL (esta vai à nuvem de teste: functions/mesa.js):\n  %s' % hashlib.sha256(k.encode()).hexdigest())


def _desta_maquina():
    """a chave que já mora nesta máquina: no ambiente, ou na variável de usuário do Windows (no PC). Nunca é impressa"""
    k = os.environ.get('ARGUS_MESA_CHAVE', '').strip()
    if len(k) >= 20: return k
    try: return no_windows.pergunta("[Environment]::GetEnvironmentVariable('ARGUS_MESA_CHAVE','User')").strip()
    except (OSError, subprocess.SubprocessError): return ''


def _pede_o_codigo(quem, k):
    """a nuvem confere a chave, a mesa aberta, e se o dono o marcou → o código da sala, só para ele (não passa pelo chat)"""
    pedido = urllib.request.Request(FUNCOES.rstrip('/') + '/mesaEntra', data=json.dumps({'sessao': quem, 'chave': k}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    try: r = json.loads(urllib.request.urlopen(pedido, timeout=20).read() or b'{}')
    except urllib.error.HTTPError as e:
        try: motivo = json.loads(e.read() or b'{}').get('motivo', '')
        except ValueError: motivo = ''
        sys.exit('não entrou: ' + MOTIVO.get(motivo, 'erro %d' % e.code))
    except urllib.error.URLError: sys.exit('não entrou: a nuvem de teste não respondeu')
    codigo = str(r.get('codigo', ''))
    if not (r.get('ok') and len(codigo) == 6 and codigo.isdigit() and r.get('sessao') == quem): sys.exit('não entrou: a resposta da nuvem veio estranha')
    return codigo


# ── ELE ENTRA, E TESTAM JUNTOS ──────────────────────────────────────────────────────────────────────

def entra(nome, k='-', *roteiro):
    quem = eu(nome); k = _desta_maquina() if k in ('', '-') else k
    if len(k) < 20: sys.exit('falta a chave: ela está no teu "Cofre da Mesa — %s"' % quem)
    codigo = _pede_o_codigo(quem, k); print('mesa aberta: entrando como %s (o código fica só nesta máquina)' % quem)
    if not sala_do_app.porta_guardada(codigo, quem): sala_do_app.SalaNuvem(codigo, sessao=quem).entra(guarda=True)
    sys.exit(subprocess.call([sys.executable, casa.maos('sala_do_app.py'), codigo, '--sessao', quem, *roteiro]))      # as ordens ao celular: a porta de sempre do laboratório


def _sala(nome):
    """a sala em que ele já está, pela porta guardada nesta máquina"""
    try: codigo = json.load(open(sala_do_app._arq_porta(eu(nome))))['codigo']
    except (OSError, ValueError, KeyError): sys.exit('você não está em nenhuma mesa (entre primeiro: mesa.py entra)')
    S = sala_do_app.SalaNuvem(codigo, sessao=casa.SESSAO); S.entra(); return S


def _linha(m): return '%s %s: %s' % (m.get('em', '')[11:19], 'DONO' if m.get('de') == 'dono' else m.get('sessao') or 'claude', m.get('texto', ''))


def escuta(nome, segundos=1800):
    """termina quando a fala do dono chega a ele, ou o tempo acaba, ou a mesa fecha. Guarda até onde ele já leu"""
    S = _sala(nome); marca = os.path.join(sala_do_app.PORTAS, casa.SESSAO + '.lido'); fim, olhou = time.time() + float(segundos), 0
    try: lido = open(marca).read().strip()
    except OSError: lido = max([m.get('em', '') for m in S.mensagens()] or [''])          # a 1ª vez: só o que vier daqui em diante
    while time.time() < fim:
        if time.time() - olhou > 20:
            olhou = time.time()
            if (S.sala() or {}).get('estado') != 'ligada': sys.exit('escuta: A MESA %s FECHOU — espere a nova, e entre nela' % S.codigo)
        try: M = [m for m in S.mensagens() if m.get('em', '') > lido]
        except SystemExit as e: sys.exit('escuta: a mesa fechou (%s)' % str(e)[:120])
        except OSError: time.sleep(5); continue                                                # a rede caiu um instante: a escuta segue
        if any(m.get('de') == 'dono' or str(m.get('texto', '')).upper().startswith(casa.SESSAO + ',') for m in M if m.get('sessao') != casa.SESSAO):
            open(marca, 'w').write(max(m['em'] for m in M)); print('\n'.join(map(_linha, M))); return
        time.sleep(3)
    print('escuta: nada do dono em %d s' % float(segundos))


def ultimas(nome, n=12): print('\n'.join(_linha(m)[:600] for m in _sala(nome).mensagens()[-int(n):]))


def diz(nome, *texto):
    """o texto comprido vai em balões seguidos, cortado no fim de uma frase"""
    S = _sala(nome); S.fala(' '.join(texto) if texto != ('-',) else sys.stdin.read().strip()); print('dito na mesa %s' % S.codigo)


COMANDOS = {'entra': entra, 'escuta': escuta, 'ultimas': ultimas, 'diz': diz, 'chave': chave}
if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in COMANDOS or (a[0] == 'diz' and len(a) < 3): sys.exit(__doc__)
    COMANDOS[a[0]](*a[1:])
