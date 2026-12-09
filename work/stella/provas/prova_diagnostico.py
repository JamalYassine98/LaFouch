# PROVA (regra 12e) — a ordem 'diagnostico' (o GRAVADOR DE BORDO, parte 2, aprovado 06/12; dono 08/12: "a ferramenta da Stella →
# Argus + sessões") no MONTÁVEL da Fila 144 (work/esbocos/reuniao-nova: base + mudanca.patch), no celular do dono simulado. O simulador
# é só o filtro; a prova de verdade é no celular dele (18b) — e a nuvem de teste precisa aceitar o campo novo da resposta (NUVEM.md 5).
#   1. um erro PROVOCADO no cômodo da ESBOCO (um botão que quebra, tocado por ordem) aparece no pacote dela, COM A PILHA;
#   2. PRIVACIDADE (parte 1): nada de cliente, peça, valor, digitado, e-mail, telefone, chave ou código da sala no pacote — e o texto
#      técnico fica (o marcador do erro, a pilha, as telas, os botões); o erro grave que vai SOZINHO à nuvem sai limpo do mesmo jeito;
#   3. o pacote do cômodo X não traz o do Y (nem o da casa do dono), e a ordem não mexe na tela do dono;
#   4. as sessões leem: tools/relatorios.py pacote (legível) e o ao_vivo.py aceita a ordem no vocabulário.
#   python3 work/stella/provas/prova_diagnostico.py [--patch <mudanca.patch>]   → "N/N"
import sys, os, json, re, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
R = casa.raiz()
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit'); sys.path.insert(0, R + '/tools'); sys.path.insert(0, R + '/work/stella/robos/argus/setor_app')
import esboco, loja, aparelhos, sim, relatorios, ao_vivo
from playwright.sync_api import sync_playwright
PATCH = sys.argv[sys.argv.index('--patch') + 1] if '--patch' in sys.argv else R + '/work/esbocos/reuniao-nova/mudanca.patch'
BASE = open(R + '/work/esbocos/reuniao-nova/base.txt').read().strip()
WWW = esboco._monta('/tmp/prova_diagnostico', BASE, os.path.abspath(PATCH)); PORTA = 8898
esboco.serve(WWW, PORTA)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
OK = []
def prova(nome, cond, extra=''):
    OK.append(bool(cond)); print(('ok   ' if cond else 'FALHA') + ' ' + nome + (' · ' + str(extra) if extra else ''))
MESA = "s=>{window.__tvEsboco({estado:'testando',codigo:'482913',vence:Date.now()+3600000,sessoes:s});}"
CHEGARAM = "n=>document.querySelectorAll('#comodos iframe').length===n&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)"
ORDEM = "o=>window.__tvCumpre(o)"
JAN = "[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo='+s)).contentWindow"
# um botão que QUEBRA, como um bug de verdade no cômodo da sessão: a mensagem leva o que nunca pode sair (o cliente, a peça, o valor,
# o digitado, o e-mail, o telefone) e um marcador técnico que tem de ficar; e um pedido à nuvem com o código da sala e uma chave
QUEBRA = """([s,m,seg])=>{const w=""" + JAN + """,d=w.document;
  let b=d.getElementById('provaQuebra');if(!b){b=d.createElement('button');b.id='provaQuebra';b.type='button';b.textContent='Prova quebra';b.style.cssText='position:fixed;left:20px;top:260px;z-index:9;min-height:44px';d.body.appendChild(b)}
  let i=d.getElementById('provaCampo');if(!i){i=d.createElement('input');i.id='provaCampo';i.name='provaCampo';i.style.cssText='position:fixed;left:20px;top:320px;z-index:9';d.body.appendChild(i)}
  // o código do botão nasce DENTRO do cômodo (um <script> dele), como o código do app: o erro é do cômodo, não da casa
  w.__provaSeg=[m,seg];const sc=d.createElement('script');sc.textContent=`window.provaSalvarVenda=function provaSalvarVenda(){const [m,seg]=window.__provaSeg;
    console.error('aviso '+m+' ao gravar '+seg.peca+' de '+seg.valor);fetch('/salas/482913/fotos/'+m+'.jpg?key=AIzaSyFALSA_chave_9999&token=tok_secreto').catch(()=>{});
    Promise.reject(new Error('promessa '+m+' recusada para '+seg.cliente));
    throw new Error(m+' falhou ao salvar a venda de '+seg.cliente+' ('+seg.peca+') por G$ '+seg.valor+' digitado '+seg.digitado+' tel 0981 555 123 e-mail '+seg.email+' "'+seg.frase+'"')}`;
  d.body.appendChild(sc);b.onclick=w.provaSalvarVenda}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    NUVEM = []   # o que o gravador manda SOZINHO (o erro grave) à nuvem de teste: o login anônimo de mentira e o commit capturado
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/identitytoolkit.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps({'localId': 'uidprova', 'idToken': 'tokprova', 'refreshToken': 'rtprova', 'expiresIn': '3600'})))
    def commit(r):
        if '/relatorios/' in (r.request.post_data or ''): NUVEM.append(r.request.post_data)
        r.fulfill(status=200, content_type='application/json', body='{}')
    c.route('**/firestore.googleapis.com/**documents:commit', commit)
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(600)
    pg.evaluate(MESA, ['ARGUS', 'ESBOCO', 'APP']); pg.wait_for_function(CHEGARAM, arg=3, timeout=30000)
    # o que NUNCA pode sair: dados de verdade da loja (um cliente — a loja de exemplo não tem, então o dono "cadastra" um, guardado e
    # passado aos cômodos pelo caminho de sempre —, a cor da 1ª peça, o preço de uma venda) e o que a sessão digita
    pg.evaluate("()=>{const S=window.__LF.S;S.clientes=(S.clientes||[]).concat([{id:'c-prova',nome:'Rosalinda Ferreyra',tel:'0981 555 123'}]);window.__LF.salvarAgora()}"); pg.wait_for_timeout(800)
    SEG = pg.evaluate("""()=>{const S=window.__LF.S,it=S.items[0]||{},v=(S.sales&&S.sales[0]&&S.sales[0].price)||25000;
      return {cliente:S.clientes[S.clientes.length-1].nome,peca:String(it.cor||it.ref||''),valor:Number(v).toLocaleString('pt-BR'),digitado:'Zebulonia Quintanilha',email:'fulana.prova@exemplo.com',frase:'pagou metade no pix'}}""")
    prova('o cliente chegou aos cômodos (os dados são um só)', pg.evaluate("()=>[...document.querySelectorAll('#comodos iframe')].every(f=>(f.contentWindow.__LF.S.clientes||[]).some(c=>c.id==='c-prova'))"))
    print('o que nunca pode sair:', json.dumps(SEG, ensure_ascii=False))
    prova('a loja tem cliente e peça de verdade para a prova', len(SEG['cliente']) >= 3 and len(SEG['peca']) >= 3, json.dumps(SEG, ensure_ascii=False))
    for ses, marca in (('ESBOCO', 'marcadoresboco'), ('ARGUS', 'marcadorargus')):
        pg.evaluate(QUEBRA, [ses, marca, SEG])
        pg.evaluate(ORDEM, {'n': 1, 'faz': 'view', 'id': 'ajustes' if ses == 'ESBOCO' else 'vendas', 'sessao': ses})
        rd = pg.evaluate(ORDEM, {'n': 2, 'faz': 'digita', 'campo': 'provaCampo', 'texto': SEG['digitado'], 'sessao': ses})
        rt = pg.evaluate(ORDEM, {'n': 3, 'faz': 'toca', 'nome': 'Prova quebra', 'sessao': ses})
        if not (rd.get('ok') and rt.get('ok')): print('  ordens', ses, rd, rt)
    pg.wait_for_timeout(1500)
    dono = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY})")
    r = pg.evaluate(ORDEM, {'n': 4, 'faz': 'diagnostico', 'sessao': 'ESBOCO'})
    ra = pg.evaluate(ORDEM, {'n': 5, 'faz': 'diagnostico', 'sessao': 'ARGUS'})
    txt, txa = r.get('diagnostico', ''), ra.get('diagnostico', '')
    ms = pg.evaluate("()=>{const w=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=ESBOCO')).contentWindow,t=performance.now();w.__rel.pacote();return Math.round(performance.now()-t)}")
    print('o pacote (com a limpeza, %d vendas na loja) leva %d ms no simulador' % (pg.evaluate("()=>(window.__LF.S.sales||[]).length"), ms))
    prova('a ordem diagnostico responde com o pacote (ok, a tela do cômodo, texto ≤ 30.000)', r.get('ok') and txt and len(txt) <= 30000 and r.get('tela') == 'ajustes', '%s · %d letras · tela %s' % (r.get('erro', 'ok'), len(txt), r.get('tela')))
    P = json.loads(txt or '{}'); PA = json.loads(txa or '{}'); anel = P.get('anel', [])
    prova('o pacote diz de qual cômodo é (aparelho.comodo) e traz o aparelho', P.get('aparelho', {}).get('comodo') == 'ESBOCO' and PA.get('aparelho', {}).get('comodo') == 'ARGUS' and P['aparelho'].get('v'), json.dumps(P.get('aparelho', {})))
    erro = next((o for o in anel if o.get('k') == 'erro' and 'marcadoresboco' in o.get('m', '') and 'falhou' in o.get('m', '')), None)
    prova('1. o erro PROVOCADO no cômodo aparece no pacote', erro is not None, erro and erro['m'][:140])
    prova('1. … COM A PILHA (a função que quebrou e o arquivo:linha:coluna)', erro and 'provaSalvarVenda' in erro.get('p', '') and re.search(r':\d+:\d+', erro.get('p', '')), erro and erro.get('p', '').split('\n')[1:3])
    prova('1. a promessa recusada e o console.error também (o técnico fica: o marcador)', any(o.get('k') == 'erro' and 'promessa' in o.get('m', '') and 'marcadoresboco' in o['m'] for o in anel) and any(o.get('k') == 'console' and 'marcadoresboco' in o.get('m', '') for o in anel))
    ca = [o.get('v') or o.get('a') for o in anel if o.get('k') in ('tela', 'toque')]
    prova('o caminho: as telas e QUAL botão (nunca o texto dele)', 'ajustes' in ca and any(x and x.startswith('botão#provaQuebra') for x in ca), ca[-6:])
    rede = [o for o in anel if o.get('k') == 'rede' and 'salas' in o.get('u', '')]
    prova('a rede: o pedido está lá, SEM o código da sala, o nome do documento e a chave/token', rede and all('482913' not in o['u'] and 'AIza' not in o['u'] and 'tok_' not in o['u'] and o['u'].endswith('?…') for o in rede), rede and rede[0]['u'])
    # 2. a privacidade: nada do que nunca pode sair, em lugar nenhum do pacote (letras miúdas também)
    def vaza(t):
        # cada palavra do que nunca pode sair, inteira (a palavra 'prova' do e-mail também está no nome técnico provaSalvarVenda)
        t = t.lower(); ach = [k + ':' + w for k, v in SEG.items() if k not in ('valor', 'email') for w in re.findall(r'[^\W\d_]{4,}', v) if re.search(r'(?<![\w])' + re.escape(w.lower()) + r'(?![\w])', t)]
        ach += [x for x in (SEG['valor'], '555 123', '0981', 'fulana', '@exemplo', 'aiza', 'tok_secreto', '482913') if x.lower() in t]
        return ach
    v1 = vaza(txt)
    prova('2. nada de cliente, peça, valor, digitado, e-mail, telefone, frase, chave, token ou código da sala no pacote', not v1, 'vazou: %s' % v1 if v1 else 'limpo')
    prova('2. nenhum número nas mensagens (valor, telefone, documento viram #)', erro and not re.search(r'\d', erro['m']), erro and erro['m'][:160])
    pg.wait_for_timeout(1500)
    sozinho = [x for x in NUVEM if 'marcadoresboco' in x]
    open('/tmp/prova_diagnostico_nuvem.json', 'w').write(json.dumps(NUVEM, ensure_ascii=False)); open('/tmp/prova_diagnostico_pacote.json', 'w').write(txt)
    v2 = vaza('\n'.join(sozinho))
    prova('2. o erro GRAVE que vai SOZINHO à nuvem de teste (relatorios/) sai limpo do mesmo jeito (mensagem, pilha e registro)', sozinho and not v2, ('%d enviados · ' % len(NUVEM)) + ('vazou: %s' % v2 if v2 else 'limpo'))
    # 3. um cômodo não traz o do outro, nem a casa do dono
    prova('3. o pacote da ESBOCO não traz o do ARGUS', 'marcadorargus' not in txt and 'marcadoresboco' in txt)
    prova('3. o pacote do ARGUS não traz o da ESBOCO (e traz o dele)', ra.get('ok') and 'marcadoresboco' not in txa and 'marcadorargus' in txa)
    casa_ = pg.evaluate("()=>window.__rel.pacote()")
    prova('3. a casa do dono não guarda o que aconteceu nos cômodos', 'marcador' not in casa_)
    depois = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY})")
    prova('3. a ordem diagnostico não mexe na tela do dono', dono == depois, '%s → %s' % (dono, depois))
    # 4. as sessões leem
    le = relatorios.le_pacote(r)
    prova('4. tools/relatorios.py pacote lê a resposta: ERROS com a pilha, o caminho, o aparelho do cômodo', 'ERROS' in le and 'provaSalvarVenda' in le and 'cômodo ESBOCO' in le and 'O CAMINHO' in le)
    print('\n'.join('    | ' + l for l in le.split('\n')[:14]))
    prova('4. o ao_vivo.py aceita a ordem (o vocabulário das sessões)', ao_vivo.confere({'faz': 'diagnostico'}) == '' and ao_vivo.confere({'faz': 'diagnostico', 'x': 1}) != '')
    outros = [e for e in E if 'marcador' not in e]
    prova('sem erro na página (fora os provocados)', not outros, '; '.join(outros[:3]))
    b.close()
print('%d/%d' % (sum(OK), len(OK)))
sys.exit(0 if all(OK) else 1)
