"""A SALA: por onde o Claudinho, ou o corpo do Argus, fala com o app do dono no celular (o LaFouch Teste): manda uma ordem, e o app devolve o que fez.

    python3 sala_do_app.py <código de 6 números> --sessao CLAUDINHO [roteiro.json | -]        (- = as ordens pela entrada, uma por linha)
    python3 sala_do_app.py <código> --sessao CLAUDINHO filme [segundos]      a tela do dono, em filme: o que acontecer nela, na hora; para no primeiro defeito
    python3 sala_do_app.py <código> --sessao CLAUDINHO mede                  quanto o celular dele aguenta (pede a vez na tela dele; uns 40 s)

    o dono abre a sala no app → quem chega entra com o código: a nuvem de teste dá um login curto, só daquela sala (nenhuma chave fica guardada)
    → manda uma ordem, conferida AQUI antes de sair: o app só obedece ao VOCABULÁRIO → a resposta, e a foto, se pedida

Cada um entra com o nome dele, e tem a fila dele. Quem usa: o corpo do Argus (central/vigia, maos/no_celular) e a mesa do Claudinho (tools/mesa.py). Quem compara a
tela é o Argus (motor/compara.py): o celular só junta as peças."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import calendar, json, os, re, time, urllib.error, urllib.parse, urllib.request
import valores

PROJETO, REGIAO = 'lafouch-teste', 'southamerica-east1'          # só o projeto de teste: a loja de verdade nunca tem salas
FOTOS = PROJETO + '.firebasestorage.app'
ESPERA_MAX = 10000                                               # milésimos: o maior "espera" que o app aceita
FILME_MAX = 60000                                                # milésimos: quanto ele segura a resposta do filme, à espera de algo novo
VOCABULARIO = {                                                  # o mesmo do app (src/nucleo/teste-ao-vivo.js): os campos que a ordem tem de ter · os que pode ter
    'aba': ({'aba': int}, {}), 'view': ({'id': str}, {}), 'toca': ({'nome': str}, {'k': int}), 'rola': ({'y': (int, float)}, {}), 'digita': ({'campo': str, 'texto': str}, {}),
    'espera': ({'ms': int}, {}), 'coleta': ({'modo': str}, {}), 'foto': ({}, {}), 'fim': ({'total': int, 'difs': int}, {}),
    # A VEZ NA TELA DO DONO: sem ela, as ordens vão ao cômodo de quem as manda (uma cópia do app, que não vale como prova). 'puxa' pede a vez, e só o dono a dá ("Posso
    # ir até a sua tela? · Pode"): a resposta é não até ele dizer sim, e ele a tira quando quiser. 'solta' = devolve
    'puxa': ({}, {}), 'solta': ({}, {}),
    'olhar': ({}, {'espera': int, 'pecas': int}),                              # a tela do dono, em filme: o que aconteceu nela desde a última vez (só se vê o LaFouch). Não toca em nada, e não precisa da vez · espera = se nada é novo, só responde quando for, ou nesses milésimos
    'mede': ({}, {}),                                            # quanto o celular dele aguenta: só com a vez
    'diagnostico': ({}, {}),                                     # o que o gravador do cômodo guardou dos últimos minutos
}


def confere(o):
    """a ordem cabe no vocabulário? → '' ou por que não. Nada fora dele chega ao celular"""
    if not isinstance(o, dict) or o.get('faz') not in VOCABULARIO: return 'fora do vocabulário'
    tem, pode = VOCABULARIO[o['faz']]
    for k, tipo in tem.items():
        if not isinstance(o.get(k), tipo) or isinstance(o.get(k), bool): return 'falta %s' % k
    for k in o:
        if k not in tem and k not in pode and k != 'faz': return 'campo estranho: %s' % k
    if o['faz'] == 'espera' and not 0 <= o['ms'] <= ESPERA_MAX: return 'espera acima de %d ms' % ESPERA_MAX
    if o['faz'] == 'olhar' and not 0 <= o.get('espera', 0) <= FILME_MAX: return 'espera acima de %d ms' % FILME_MAX
    return 'coleta só "retrato"' if o['faz'] == 'coleta' and o['modo'] != 'retrato' else ''


# ── A PORTA DE CADA UM, guardada nesta máquina, fora do projeto ─────────────────────────────────────────────

PORTAS = os.environ.get('MESA_PORTAS') or os.path.join(os.path.expanduser('~'), '.mesa')


def _arq_porta(sessao): return os.path.join(PORTAS, '%s.json' % sessao)


def guarda_porta(codigo, sessao, porta):
    os.makedirs(PORTAS, mode=0o700, exist_ok=True); f = _arq_porta(sessao)
    with os.fdopen(os.open(f + '.novo', os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), 'w') as a: json.dump({'codigo': str(codigo), 'porta': porta}, a)
    os.replace(f + '.novo', f)


def porta_guardada(codigo, sessao):
    """a que ele já abriu nesta sala, se ainda serve: enquanto a sala viver, com o que renova o login; sem isso, só na primeira hora"""
    try: g = json.load(open(_arq_porta(sessao)))
    except (OSError, ValueError): return None
    p = g.get('porta') or {}
    return p if g.get('codigo') == str(codigo) and (p.get('renova') or p.get('vence', 0) / 1000.0 > time.time() + 30) else None


def partes(texto, n=500):
    """o texto em pedaços de até n letras (o que cabe num balão), cortados no fim de uma frase; se ela não couber, no fim de uma palavra; nunca no meio de um bloco de código"""
    texto, saida = (texto or '').strip(), []
    while len(texto) > n:
        corte = max(texto.rfind(x, 0, n) for x in ('. ', '? ', '! ', ': ', '\n'))
        corte = corte + 1 if corte > n // 3 else (texto.rfind(' ', 0, n) if texto.rfind(' ', 0, n) > 0 else n)
        if texto[:corte].count('```') % 2:   # o corte cairia DENTRO de um bloco ``` (o Copiar quebraria): corta antes do bloco
            ini = texto.rfind('```', 0, corte)
            corte = ini if ini > 0 else corte
        saida.append(texto[:corte].strip()); texto = texto[corte:].strip()
    return saida + ([texto] if texto else [])


class SalaNuvem:
    """uma sala, com o crachá de quem entrou nela. base e funcoes = outro endereço (a prova)"""
    FOLGA = 600                     # segundos: o relógio do celular e o do PC podem diferir
    inicio = 0                      # a última ordem desta fila que já existe na sala

    def __init__(self, codigo, base='https://firestore.googleapis.com', funcoes=None, sessao=casa.SESSAO):
        self.codigo, self.base, self.sessao = codigo, base.rstrip('/'), sessao; self.funcoes = funcoes or 'https://%s-%s.cloudfunctions.net' % (REGIAO, PROJETO)
        self.token, self.renova, self.tok_vence, self._falas = None, None, 0, None

    # o login: vence em 1 hora, e a sala não; antes de vencer, renova
    def _login(self, token, renova, dura): self.token, self.renova, self.tok_vence = token, renova, time.time() + int(dura or 3600)

    def _renova(self):
        r = urllib.request.Request('%s/v1/token?key=%s' % (os.environ.get('SALA_TOKEN', 'https://securetoken.googleapis.com').rstrip('/'), casa.CHAVE_PUBLICA[PROJETO]), method='POST', headers={'Content-Type': 'application/x-www-form-urlencoded'},
                                   data=urllib.parse.urlencode({'grant_type': 'refresh_token', 'refresh_token': self.renova}).encode())
        try: t = json.load(urllib.request.urlopen(r, timeout=20))
        except urllib.error.HTTPError as e: raise SystemExit('sala: o crachá não renovou (%d)' % e.code)
        self._login(t['id_token'], t.get('refresh_token', self.renova), t.get('expires_in'))

    def _em_dia(self):
        if self.renova and time.time() > self.tok_vence - 300: self._renova()

    def _pede(self, metodo, url, corpo=None, auth=True):
        if auth: self._em_dia()
        r = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo is not None else None, method=metodo, headers={'Content-Type': 'application/json', **({'Authorization': 'Bearer ' + self.token} if auth and self.token else {})})
        try: return json.load(urllib.request.urlopen(r, timeout=20))
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            raise SystemExit('sala: %s %s → %d %s' % (metodo, url.split('/documents/')[-1], e.code, e.read()[:200]))

    def _doc(self, caminho=''): return '%s/v1/projects/%s/databases/(default)/documents/salas/%s%s' % (self.base, PROJETO, self.codigo, caminho)

    def _pergunta(self, colecao, onde, **mais): return [x['document'] for x in self._pede('POST', self._doc(':runQuery'), {'structuredQuery': {'from': [{'collectionId': colecao}], 'where': onde, **mais}}) or [] if isinstance(x, dict) and x.get('document')]

    def entra(self, guarda=False):
        """UM CRACHÁ POR SESSÃO: cada entrada derruba a de antes; por isso quem já entrou nesta sala usa a porta que guardou. guarda = quem entra primeiro a guarda"""
        porta = porta_guardada(self.codigo, self.sessao); daqui = bool(porta); porta = porta or self._abre()
        if porta.get('renova'): self.renova = porta['renova']; self._renova()
        else:
            t = self._pede('POST', '%s/v1/accounts:signInWithCustomToken?key=%s' % (os.environ.get('SALA_AUTH', 'https://identitytoolkit.googleapis.com').rstrip('/'), casa.CHAVE_PUBLICA[PROJETO]), {'token': porta['token'], 'returnSecureToken': True}, auth=False)
            self._login(t['idToken'], t.get('refreshToken'), t.get('expiresIn'))
            if guarda or daqui: porta = dict(porta, renova=self.renova) if self.renova else porta; guarda_porta(self.codigo, self.sessao, porta)
        self.porta, self.inicio = porta, self._ultima_ordem()

    def _abre(self):
        r = urllib.request.Request(self.funcoes + '/salaEntra', data=json.dumps({'codigo': self.codigo, 'sessao': self.sessao}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
        try: return json.load(urllib.request.urlopen(r, timeout=20))
        except urllib.error.HTTPError as e:
            try: motivo = json.loads(e.read()).get('motivo', '')
            except ValueError: motivo = ''
            raise SystemExit('a sala não abriu: %s' % {'codigo': 'código errado, vencido ou já em uso', 'bloqueado': 'muitos códigos errados — espere 10 min', 'so-teste': 'isso só existe no projeto de teste', 'sessao': 'sessão fora da lista'}.get(motivo, 'erro %d' % e.code))

    def _ultima_ordem(self):
        """a numeração continua depois da maior que já existe com o nome dele (a sala dura dias). Perguntam-se só os nomes"""
        nome = lambda fim: {'referenceValue': '%s/ordens/%s-%s' % (self._doc().split('/v1/', 1)[1], self.sessao, fim)}; campo = {'fieldPath': '__name__'}; filtro = lambda op, v: {'fieldFilter': {'field': campo, 'op': op, 'value': v}}
        D = self._pergunta('ordens', {'compositeFilter': {'op': 'AND', 'filters': [filtro('GREATER_THAN_OR_EQUAL', nome('0')), filtro('LESS_THAN', nome(':'))]}}, select={'fields': [campo]})
        return max([int(m.group(1)) for d in D for m in [re.match(re.escape(self.sessao) + r'-(\d+)$', d['name'].rsplit('/', 1)[-1])] if m] or [0])

    # a ordem, e a resposta dela
    def _id(self, n): return '%s-%04d' % (self.sessao, n)

    def sala(self): return valores.do_documento(self._pede('GET', self._doc()))

    def manda(self, n, ordem):
        """a ordem nasce com a hora do servidor: o celular as cumpre na ordem de chegada"""
        self._pede('POST', self._doc().split('/documents/')[0] + '/documents:commit', {'writes': [{'update': {'name': self._doc('/ordens/' + self._id(n)).split('/v1/', 1)[1], 'fields': valores.campos(dict(ordem, n=n))},
            'currentDocument': {'exists': False}, 'updateTransforms': [{'fieldPath': 'criada', 'setToServerValue': 'REQUEST_TIME'}]}]})

    def resposta(self, n): r = self._pede('GET', self._doc('/respostas/' + self._id(n))); return valores.do_documento(r) if r else None

    def baixa(self, caminho):
        """uma foto da sala → os bytes, ou None"""
        self._em_dia(); u = '%s/v0/b/%s/o/%s?alt=media' % (os.environ.get('SALA_STORAGE', 'https://firebasestorage.googleapis.com').rstrip('/'), FOTOS, urllib.parse.quote(caminho, safe=''))
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'Authorization': 'Firebase ' + (self.token or '')}), timeout=30).read()
        except (urllib.error.HTTPError, ValueError): return None

    # as falas da mesa
    def fala(self, texto):
        for i, parte in enumerate(partes(texto)):
            t = time.time() + i / 1000; self._pede('POST', self._doc('/mensagens'), {'fields': valores.campos({'de': 'claude', 'sessao': self.sessao, 'texto': parte, 'em': time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(t)) + '.%03dZ' % int(t % 1 * 1000)})})

    def mensagens(self):
        """todas, em ordem → [{de, sessao, texto, em}]. LÊ SÓ O QUE É NOVO: a primeira vez traz a conversa; as outras, só o que veio depois da última, menos a
        folga (a nuvem cobra por documento lido). A fala que mudou troca a de antes, pelo nome do documento"""
        D = None
        if self._falas:
            try: desde = calendar.timegm(time.strptime(max(m.get('em', '') for m in self._falas.values())[:19], '%Y-%m-%dT%H:%M:%S')) - self.FOLGA
            except ValueError: desde = None
            if desde is not None: D = self._pergunta('mensagens', {'fieldFilter': {'field': {'fieldPath': 'em'}, 'op': 'GREATER_THAN', 'value': valores.para_a_nuvem(time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(desde)))}}, orderBy=[{'field': {'fieldPath': 'em'}}])
        if D is None: D = (self._pede('GET', self._doc('/mensagens?pageSize=300&orderBy=em')) or {}).get('documents', []); self._falas = {}
        for d in D: self._falas[d['name']] = valores.do_documento(d)
        return sorted(self._falas.values(), key=lambda m: m.get('em', ''))


def roda(sala, roteiro, espera=60, log=print):
    """UM ROTEIRO: manda cada ordem, espera a resposta dela, e para se o dono parar → {feitas, falhas, parada}"""
    sala.entra(); log('sala %s ligada · app %s' % (sala.codigo, sala.sala().get('versao', '?'))); feitas, falhas, i = [], [], sala.inicio
    for o in roteiro:
        i += 1; motivo = confere(o)
        if motivo: falhas.append({'n': i, 'ordem': o, 'erro': motivo}); log('  %02d RECUSADA (%s): %s' % (i, motivo, o)); continue
        r = uma(sala, i, o, espera)
        if r == PARADA: log('o dono parou o teste no passo %d' % i); return {'feitas': feitas, 'falhas': falhas, 'parada': i}
        if not r: falhas.append({'n': i, 'ordem': o, 'erro': 'sem resposta em %d s' % espera}); log('  %02d SEM RESPOSTA: %s' % (i, o)); break
        (feitas if r.get('ok') else falhas).append(dict(r, ordem=o)); log('  %02d %s %s · tela %s%s' % (i, 'ok ' if r.get('ok') else 'ERRO', o['faz'], r.get('tela', '?'), (' · ' + r['erro']) if r.get('erro') else ''))
    return {'feitas': feitas, 'falhas': falhas}


PARADA = 'parada'


def uma(sala, n, ordem, espera=60):
    """uma ordem → o que o celular respondeu · PARADA = o dono parou o teste · None = não respondeu nesse tempo. De segundo em segundo: fora do PC não há a escuta ao vivo"""
    sala.manda(n, ordem); ate = time.time() + espera
    while time.time() < ate:
        try: r = sala.resposta(n); parou = not r and sala.sala().get('estado') == PARADA
        except OSError: time.sleep(3); continue                  # a rede caiu um instante
        if r or parou: return r or PARADA
        time.sleep(1)


# ── A MEDIDA DO CELULAR ───────────────────────────────────────────────────────────────────────────────────────────────────────────

def mede(sala, log=print):
    """QUANTO O CELULAR DELE AGUENTA: pede a vez ("Posso ir até a sua tela?"), mede, e devolve a tela → as linhas da medida"""
    sala.entra(); n = sala.inicio; log('esperando o "Pode" do dono…')
    for i, (o, espera) in enumerate((({'faz': 'puxa'}, 180), ({'faz': 'mede'}, 90), ({'faz': 'solta'}, 30)), n + 1):
        r = uma(sala, i, o, espera)
        if o['faz'] == 'mede': c = (r or {}).get('coleta', {}) if r != PARADA else {}; L = c.get('linhas') or ['não mediu: %s' % ((r or {}).get('erro') if r != PARADA else 'o dono fechou a mesa')]; log('\n'.join(['a tela dele: %s, %s pontos por ponto' % (c.get('tela', '?'), c.get('pontos', '?'))] + L))
        elif o['faz'] == 'puxa' and not (isinstance(r, dict) and r.get('ok')): log('sem a vez na tela dele: %s' % ((r or {}).get('erro') if isinstance(r, dict) else 'ele não respondeu')); return []
    return L


if __name__ == '__main__':
    a, quem = sys.argv[1:], casa.SESSAO
    if '--sessao' in a: i = a.index('--sessao'); quem = a[i + 1].upper(); del a[i:i + 2]
    if not a or not (a[0].isdigit() and len(a[0]) == 6): sys.exit(__doc__)
    sala = SalaNuvem(a[0], base=os.environ.get('SALA_FIRESTORE', 'https://firestore.googleapis.com'), funcoes=os.environ.get('SALA_FUNCOES'), sessao=quem)
    if a[1:2] == ['filme']: import tela_ao_vivo; tela_ao_vivo.assiste(sala, float(a[2]) if len(a) > 2 else 60); sys.exit()
    if a[1:2] == ['mede']: mede(sala); sys.exit()
    r = roda(sala, [{'faz': 'foto'}] if len(a) < 2 else [json.loads(l) for l in sys.stdin if l.strip()] if a[1] == '-' else json.load(open(a[1])))
    for f in r['feitas']:
        if f.get('diagnostico'):                                 # guardado fora do repositório, e lido na hora
            sys.path.insert(0, os.path.join(casa.raiz(), 'tools')); import relatorios
            arq = relatorios.guarda_pacote(f['diagnostico'], '%s-%04d' % (quem, f.get('n', 0))); print(relatorios.le_pacote(f['diagnostico'])); print('guardado em', os.path.relpath(arq, casa.raiz()))
    print(json.dumps({'feitas': len(r['feitas']), 'falhas': r['falhas']}, ensure_ascii=False, indent=1))
