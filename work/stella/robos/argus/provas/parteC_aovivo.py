import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · prova do AO VIVO da Sala (motor/aovivo.py, 03/12): uma fila pequena DE VERDADE (2 telas no comparador, 2 olhos) escreve
# stellaArgus/app e as fotos no EMULADOR do Firebase, com as regras do teste (firestore.teste.rules e storage.teste.rules, as da NUVEM).
# Uso (do ramo da NUVEM ou do main depois de juntado; regras na pasta de trabalho):
#   firebase emulators:exec --only firestore,storage --project lafouch-teste "python3 work/stella/robos/argus/provas/parteC_aovivo.py"
#   (firebase.json com firestore.rules = firestore.teste.rules, storage.rules = storage.teste.rules, portas 8080 e 9199)
import os, sys, json, time, threading, urllib.request, urllib.error
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
for p in ('motor', 'setor_app', 'setor_nuvem'): sys.path.insert(0, os.path.join(A, p))
os.chdir(R); os.environ.update(ARGUS_PLANTAO='1', ARGUS_ESTADO='/tmp/argus-prova-aovivo')
import fila, abrir, aovivo
FS, ST = os.environ.get('FIRESTORE_EMULATOR_HOST'), os.environ.get('FIREBASE_STORAGE_EMULATOR_HOST')


def le(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'Authorization': 'Bearer owner'})).read())


def doc(): return le('http://%s/v1/projects/lafouch-teste/databases/(default)/documents/stellaArgus/app' % FS)['fields']


def foto(c): return le('http://%s/v0/b/%s/o/stellaArgus%%2Fapp%%2F%s.jpg' % (ST, aovivo.BUCKET, c))


def principal():
    if not (FS and ST): raise SystemExit('rode dentro do emulador do Firebase (firestore + storage)')
    P = []; ok = lambda nome, v, det='': (P.append(v), print(('ok    ' if v else 'FALHA ') + nome + (' · ' + str(det)[:160] if det else '')))
    vistos, fim = [], [False]
    def espia():   # como o app: lê o documento enquanto a fila trabalha
        while not fim[0]:
            try: d = doc(); vistos.append((d['updateTime'] if 'updateTime' in d else time.time(), json.dumps(d.get('olhos'), ensure_ascii=False)))
            except Exception: pass
            time.sleep(0.5)
    threading.Thread(target=espia, daemon=True).start()
    rod = 'prova-aovivo-%d' % time.time()
    itens = [(['compara', i, 'escuro'], 'itens:comparador', [i, 'escuro']) for i in ('app-caixa', 'app-ajustes')]
    r = fila.roda('app', rod, itens, olhos=2, env={'ARGUS_PORTA': str(abrir.porta_hoje())}); fim[0] = True
    ok('a fila confere as 2 telas', len(r) == 2 and all(x['ok'] for x in r.values()))
    ok('no meio da fila a Sala vê os olhos e a tela de cada um', any('"tela": {"stringValue": "' in o for _, o in vistos), len(vistos))
    d = doc()
    ok('o documento fecha com feitas = total', d['feitas']['integerValue'] == d['total']['integerValue'] == '2')
    av = d['aviso'].get('mapValue', {}).get('fields', {})
    ok('o aviso leva o texto, as duas fotos e a zona', bool(av.get('texto')) and 'agora' in json.dumps(av) and 'aprovado' in json.dumps(av) and 'zona' in av)
    ok('o onde vem do crachá (pc)', d['onde']['stringValue'] == 'pc')
    for c in ('1-agora', '2-agora'):   # a foto de cada olho NÃO sobe mais (a câmera viva, dono 16/12 07:55): só as do aviso
        try: foto(c); ok('a foto do olho %s não sobe' % c, False)
        except urllib.error.HTTPError as e: ok('a foto do olho %s não sobe' % c, e.code == 404, e.code)
    for c in ('0-agora', '0-aprovado'):
        try: m = foto(c); ok('foto %s em JPEG e < 400 KB' % c, m['contentType'] == 'image/jpeg' and int(m['size']) < 400 * 1024, m['size'])
        except urllib.error.HTTPError as e: ok('foto %s' % c, False, e.code)
    try: aovivo.foto('app', 1, 'outra', b'x'); ok('nome de foto fora do padrão é recusado', False)
    except urllib.error.HTTPError as e: ok('nome de foto fora do padrão é recusado', e.code == 403)
    aovivo.selo('app', rod, {'selo': True, 'commit': 'prova', 'falhas': 0, 'minutos': 0.1, 'resumo': 'prova'})
    s = doc()['selo'].get('mapValue', {}).get('fields', {})
    ok('o selo vai no fim com os números da última fila', s.get('dado', {}).get('booleanValue') is True and doc()['feitas']['integerValue'] == '2')
    os.environ['ARGUS_PLANTAO'] = '0'; os.environ.pop('FIRESTORE_EMULATOR_HOST')
    ok('fora das rodadas de verdade o ao vivo fica calado', not aovivo.ligado())
    import shutil; shutil.rmtree('/tmp/argus-prova-aovivo', ignore_errors=True)
    print('RESULTADO: %d/%d' % (sum(P), len(P))); sys.exit(0 if all(P) else 1)


if __name__ == '__main__':   # a fila abre os olhos com 'spawn': sem esta guarda cada olho rodaria a prova de novo
    principal()
