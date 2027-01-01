"""A SAÚDE DE CADA MOTOR: falhou três vezes seguidas, fica de fora por dez minutos, e o seguinte entra; um acerto zera a conta. O que uma máquina descobre vale para
todas: vai também à nuvem (stellaAprendizado/saude). Sem ela, vale o que esta máquina viu."""
import os, time
import casa, guarda

SEGUIDAS, PAUSA = 3, 600
AQUI = {}                        # o que esta máquina viu: o motor → {'falhas': seguidas, 'ate': quando volta}
NA_NUVEM, RELE = ('stellaAprendizado', 'saude'), 60
_LIDO = [0.0, {}]                # (quando li, {o motor: quando volta})


def doente(nome): return volta(nome) > time.time()
def volta(nome): return max((AQUI.get(nome) or {}).get('ate', 0), _na_nuvem().get(nome, 0))


def falhou(nome):
    s = AQUI.setdefault(nome, {'falhas': 0, 'ate': 0}); s['falhas'] += 1
    if s['falhas'] >= SEGUIDAS: s['ate'] = time.time() + PAUSA; s['falhas'] = 0; _guarda(nome, s['ate'])


def acertou(nome):
    if AQUI.pop(nome, None) is not None or _na_nuvem().get(nome): _guarda(nome, 0)


def _caderno(): p = casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return (*NA_NUVEM, os.path.join(p, 'saude.jsonl'))
def _linhas(): return [x for x in guarda.le(*_caderno()) if isinstance(x, dict) and x.get('degrau')]


def _na_nuvem():
    """quando volta cada motor doente, lido no máximo uma vez por minuto"""
    if time.time() - _LIDO[0] > RELE:
        try: _LIDO[1] = {x['degrau']: x['ate'] for x in _linhas()}
        except Exception: pass
        _LIDO[0] = time.time()
    return _LIDO[1]


def _guarda(nome, ate):
    """ate = 0: ele sarou, e sai da lista"""
    try:
        guarda.muda(*_caderno(), lambda L: [x for x in L if x['degrau'] != nome] + ([{'degrau': nome, 'ate': ate}] if ate else []))
        _LIDO[1] = {k: v for k, v in {**_LIDO[1], nome: ate}.items() if v}
    except Exception: pass
