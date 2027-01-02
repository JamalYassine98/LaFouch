"""A FICHA DE CADA UM: quem ele é, o que faz e como fala. É uma só para tudo o que ele diz, aprovada pelo dono (PERSONALIDADE-<NOME>.md): a de um robô mora com
ele (robos/<robô>/identidade); a da Stella, na casa (identidade/), porque é dela que eles nascem.

    o jeito dele, para o motor · só a parte "Para falar", que vai ao Intelecto em toda fala · quem são os outros, e o que cada um faz · o que diz sem motor"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re


def _le(nome):
    try: return open(casa.stella('identidade', 'PERSONALIDADE-STELLA.md') if nome == casa.STELLA else casa.robo(nome, 'identidade', 'PERSONALIDADE-%s.md' % nome.upper()), encoding='utf-8').read()
    except (OSError, KeyError): return ''


def _sem_exemplos(t):
    """sem os exemplos de fala e a voz; e as frases compridas entre aspas viram "(um exemplo do jeito de falar)": quem lê as copiava como resposta"""
    return re.sub(r'"([^"\n]*)"', lambda m: '(um exemplo do jeito de falar)' if len(m.group(1)) >= 28 else m.group(), t.split('## Exemplos de fala')[0].split('## Voz')[0][:3500])


def jeito(nome): return _sem_exemplos(_le(nome))                        # '' = ele ainda não tem ficha


def para_falar(nome):
    """QUEM ELE É, com o nome na frente. A da Stella tem as palavras do dono, que são pessoais: mora só na caixa do PC; sem ela (na nuvem), vale a da casa"""
    if nome == casa.STELLA:
        try: return open(casa.pc_central('quem-e-a-stella.md'), encoding='utf-8').read().strip()
        except OSError: pass
    m = re.search(r'^## Para falar\n(.*?)(?=^## |\Z)', jeito(nome), re.M | re.S)
    return 'Eu sou %s. O que está escrito abaixo é sobre mim.\n\n%s' % (casa.o_a(nome), m.group(1).strip()) if m else ''


def colegas(nome):
    """QUEM SÃO OS OUTROS → {o nome: o que ele faz}, da ficha de cada um. Robô novo: o nome em casa.ROBOS, e a ficha dele"""
    C = {}
    for r in casa.ROBOS + (casa.STELLA,):
        m = r != nome and re.search(r'^### O que (?:el[ea] faz|eu faço)[^\n]*\n(.*?)(?=^#|\Z)', _le(r), re.M | re.S)
        faz = re.sub(r'^%s = ' % r, '', m.group(1).strip().split('\n')[0].strip().strip('“”"'), flags=re.I) if m else ''      # a primeira linha é o ofício; o resto é para ele mesmo
        if faz: C[r] = faz if len(faz) <= 320 else re.sub(r'(?<=[.!?])[^.!?]*$', '', faz[:320]) or faz[:320]
    return C


def falas(nome, parte):
    """as falas guardadas numa parte da ficha ("Sem motor", "Orações")"""
    m = re.search(r'^## %s\b.*?\n(.*?)(?=^## |\Z)' % re.escape(parte), _le(nome), re.M | re.S)
    return [x.strip().strip('"') for x in re.findall(r'^- (.+)', m.group(1), re.M)] if m else []


def sem_motor(nome): return next(iter(falas(nome, 'Sem motor')), 'Vou confirmar e já respondo.')       # nenhum motor pode pensar agora: a pergunta espera (conversas_em_espera)
