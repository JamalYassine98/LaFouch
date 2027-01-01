"""COMO A NUVEM GUARDA UM VALOR: o Firestore quer cada um com o tipo dele ({'integerValue': '3'}), e o Python, só o valor. Um lugar só para ir e voltar."""
import calendar, time


def para_a_nuvem(v):
    """do Python para a nuvem"""
    if v is None: return {'nullValue': None}
    if isinstance(v, bool): return {'booleanValue': v}
    if isinstance(v, int): return {'integerValue': str(v)}
    if isinstance(v, float): return {'doubleValue': v}
    if isinstance(v, dict): return {'mapValue': {'fields': campos(v)}}
    if isinstance(v, (list, tuple)): return {'arrayValue': {'values': [para_a_nuvem(x) for x in v]}}
    return {'stringValue': str(v)}


def campos(d): return {k: para_a_nuvem(v) for k, v in d.items()}


def segundos(hora):
    """a hora da nuvem (2026-12-31T22:10:00.5Z), em segundos"""
    return calendar.timegm(time.strptime(hora[:19], '%Y-%m-%dT%H:%M:%S')) + (float('0' + hora[19:].rstrip('Z')[:4]) if hora[19:20] == '.' else 0)


def da_nuvem(x, hora=segundos):
    """da nuvem para o Python · hora = o que se faz com uma hora: vira segundos; com str, fica como veio"""
    for tipo, faz in (('stringValue', str), ('integerValue', int), ('doubleValue', float), ('booleanValue', bool), ('timestampValue', hora)):
        if tipo in x: return faz(x[tipo])
    if 'arrayValue' in x: return [da_nuvem(y, hora) for y in x['arrayValue'].get('values', [])]
    if 'mapValue' in x: return do_documento(x['mapValue'], hora)
    return None


def do_documento(d, hora=segundos): return {k: da_nuvem(x, hora) for k, x in (d or {}).get('fields', {}).items()}
