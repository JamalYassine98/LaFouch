import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA · O TREINO DO LoRA DO INTELECTO MAIOR, POR MATÉRIA (dono 16/12 22:45: "lora… aprende de verdade" · 17/12 00:37: "dar um treino pesado…
# abranger todas as matérias" · 00:50: "sempre melhorar ou corrigir o que existe"; estudo: work/esbocos/intelecto-maior-no-cerebro/
# ESTUDO-APRENDER-SEM-ESQUECER.md). Um LoRA é o que ela aprendeu de UMA matéria, num arquivo AO LADO do Gemma (o modelo não é mexido).
# Este é o programa que treinou o LoRA da língua real em 16/12 (os passos 3 a 5 da outra sessão), trazido ao projeto: UM arquivo, a MATÉRIA
# como parâmetro, a carga do modelo dentro, os caminhos pela casa — sem as medidas daquela vez (elas falavam com funções que já saíram).
#   O MATERIAL de cada matéria (MATERIAS, abaixo) → exemplos (o pedido da aula · a pergunta · a resposta certa no formulário da aula):
#     lingua-real — a fala suja → a fala limpa (supergerar.gerar_real: certo por construção).
#     situacao    — AULA COM CORREÇÃO (dono 16/12: "ela anota e recebe a correção na hora se errar"): `rotula` faz o maior responder, com o
#                   livro, as perguntas do treino; o que ele ACERTOU fica como ele escreveu (a revisão: não esquecer) e o que ERROU é corrigido
#                   pelo gabarito (o novo: aprender). O gabarito é certo por construção (supergerar.gerar_situacao).
#   A PROVA GUARDADA: 10% das SITUAÇÕES da colheita (supergerar._da_parte, um lugar só) — o treino nunca as vê; a perda nelas escolhe o MELHOR
#   ponto e para o treino quando deixa de melhorar (PACIENCIA).
#   A PLACA É DIVIDIDA: o treino mede, antes de cada pedacinho, o que os OUTROS programas usam (o Intelecto ligado, o jogo do dono) e se ajusta
#   sozinho (Teto, Amplia, o modo leve); cai → o vigia abre de novo e ele retoma do último ponto salvo.
#   Enquanto o treino roda (comando treina|vigia) e a conversa está calada, o plantão tira o Intelecto da placa (central/plantao.maior_de_pe): a placa é do treino.
#   O RESULTADO FICA NA ESCOLA — casa.pc_escola('lora', <matéria>, materia='intelecto'). Ir ao cérebro (virar .gguf em pc_cerebro('intelecto',
#   'lora'), onde o maior o carrega) é outro passo, depois de o dono ver as notas.
# Uso (o python da matéria intelecto no PC; pedido "estuda"):
#   lora.py rotula <matéria>            (só as matérias de aula com correção)
#   lora.py vigia <matéria> [opções]    (o treino de verdade: se cair, abre de novo e retoma)
#   lora.py treina <matéria> --recupera [--epocas K] [--aquece N]   (a AULA DE RECUPERAÇÃO: as que ela esqueceu na prova da lista voltam com a resposta de antes; fica em <escola>/recupera)
#   lora.py nao_e <matéria> [--n N]     (a experiência do "não é": sem treino, as candidatas mostram o que NÃO são; fica na escola)
#   lora.py nota <matéria>              (a NOTA de verdade: as perguntas da prova guardada, sem e com o LoRA treinado; fica na escola)
#   lora.py treina <matéria> [--saida DIR] [--max-passos K] [--avalia N] [--n-prova N] [--salva-min M] [--volta-seg S] [--so-mede]
import os, re, json, time, math, gc, glob, random, argparse, subprocess
sys.path[:0] = [casa.cerebro(), casa.escola()]

GEMMA = casa.pc_escola('candidatos', 'gemma-4-e4b-hf', materia='intelecto')   # o Gemma em precisão cheia (o do treino; o da conversa é o .gguf do maior)
COLHEITA = casa.escola('intelecto', 'colheita')
MATERIAS = {   # seq = o teto de tokens de um exemplo (maior é descartado: cortar tiraria a resposta) · micros = os degraus do micro-lote (LOTE é múltiplo de todos)
    'lingua-real': {'seq': 700, 'micros': (4, 8, 16)},
    'situacao': {'seq': 1000, 'micros': (2, 4, 8), 'rotulos': {'treino': 3000, 'prova': 300}},
}
MATERIA = SAIDA = None; SEQ_MAX = 700; MICROS = (4, 8, 16)   # a matéria em curso (materia(), abaixo)
LOTE, LR, EPOCAS, AQUECE = 64, 2e-4, 2, 20
TENTATIVAS, ESPERA = 3, 5          # (b): quantas vezes refaz no mesmo modo e quanto espera (s)
PACIENCIA = 3                      # medidas da prova sem melhorar até parar
GB = 1024 ** 3


def materia(nome):
    """escolhe a matéria: a pasta dela na escola do PC e os tamanhos dela"""
    global MATERIA, SAIDA, SEQ_MAX, MICROS
    if nome not in MATERIAS: sys.exit('matéria sem material de LoRA: %s (há: %s)' % (nome, ' · '.join(MATERIAS)))
    MATERIA, SAIDA, SEQ_MAX, MICROS = nome, casa.pc_escola('lora', nome, materia='intelecto'), MATERIAS[nome]['seq'], MATERIAS[nome]['micros']
    Amplia.degraus = MICROS; os.makedirs(SAIDA, exist_ok=True)


def _aula():
    """a aula mais nova da matéria (o mesmo arquivo que a conversa usa: intelecto.maior.aula)"""
    return json.load(open(sorted(glob.glob(casa.escola('intelecto', 'base', MATERIA, '*.json')))[-1], encoding='utf-8'))


def gb(x): return round(x / GB, 3)


class Log:
    def __init__(self, arq): os.makedirs(os.path.dirname(arq), exist_ok=True); self.f = open(arq, 'a', encoding='utf-8')
    def __call__(self, *a):
        s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a); print(s, flush=True); self.f.write(s + '\n'); self.f.flush()


def smi():
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used,memory.total,utilization.gpu', '--format=csv,noheader'], capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e: return 'ERRO %r' % e


def smi_mib(s=None):
    try: return int((s or smi()).split(',')[0].split()[0])
    except Exception: return None


def sistema(s=None):
    """O uso TOTAL do sistema (todos os programas): placa pelo nvidia-smi, RAM e CPU pelo psutil."""
    import psutil
    v = psutil.virtual_memory()
    return 'SISTEMA placa %s | RAM usada %.1f/%.1f GB (%.0f%%) | CPU %.0f%%' % (
        s or smi(), (v.total - v.available) / GB, v.total / GB, v.percent, psutil.cpu_percent(None))


class Teto:
    """No Windows (WDDM) a placa é virtual: quando outro programa pega memória, NÃO vem erro — o sistema empurra
    memória para a RAM e tudo fica lento (o jogo do dono também). Por isso o treino se dá um TETO: o que a placa
    tem menos o que os OUTROS usam (nvidia-smi, que vê todos) menos uma folga. Passou do teto = OOM de verdade
    (set_per_process_memory_fraction) -> (b) -> (c). Medido antes de cada micro-passo."""
    # cheia: a placa com menos que isto livre está LOTADA (passo 4, medido: o treino sozinho no degrau 16 deixou 922 MiB
    # livres e rodou sem lentidão; com o ocupador sobraram 347 MiB e o micro-passo ficou 7x mais lento)
    base = ctx = None; total = None; folga = 300; cheia = 512; outros = teto = livre = lixo = 0; lotada = aperto = False
    leve_mib = 3900      # o que o modo leve precisa (medido sozinho: pico 3,395 GB alocado, 3,51 reservado; + folga)
    txt = ''             # a última leitura do nvidia-smi (vai para o log)

    @staticmethod
    def ajusta(sem_teto=False):
        import torch
        Teto.txt = smi(); u = smi_mib(Teto.txt)
        if u is None or Teto.ctx is None: return
        Teto.outros = max(0, u - (torch.cuda.memory_reserved() >> 20) - Teto.ctx)
        Teto.livre = Teto.total - Teto.outros - Teto.folga          # o teto que a conta do nvidia-smi dá
        # placa LOTADA (o Windows já empurra memória para a RAM e o nvidia-smi para perto do limite, então "outros" sai
        # menor do que é). Acima do primeiro degrau, primeiro o micro-lote desce (Amplia.escolhe); no primeiro degrau
        # vira APERTO: o teto cai para o que o modo leve precisa, o normal dá OOM (b) e passa ao leve (c).
        Teto.lotada = u >= Teto.total - Teto.cheia
        if Teto.lotada and Amplia.nivel == 0: Teto.aperto = True
        # lixo = pedaço da placa que o cache não consegue devolver (fragmentação; parado, o Windows o tira sem custo)
        Teto.teto = min(Teto.livre, Teto.leve_mib + Teto.lixo) if Teto.aperto else Teto.livre
        torch.cuda.set_per_process_memory_fraction(1.0 if sem_teto else max(0.05, min(1.0, Teto.teto / Teto.total)))


class Amplia:
    """O degrau do micro-lote. Aprende quanto a placa RESERVA (o que o nvidia-smi vê) por posição (exemplo x token) acima
    do fixo (pesos, otimizador, acumulado) e escolhe o maior degrau que cabe no teto do nvidia-smi; sobe um degrau por
    vez, só se depois de subir a placa ainda ficar fora da faixa LOTADA (Teto.cheia) e só ESPERA segundos depois da
    última descida (logo depois de o outro programa entrar, o nvidia-smi ainda não o mostra inteiro); desce direto ao
    que cabe. O lote efetivo NÃO muda: só o número de micro-passos do passo."""
    nivel = 0; k = 0.0; log = None; degraus = MICROS; desceu = 0.0; espera = 60

    @staticmethod
    def aprende(m, L, gasto):
        Amplia.k = max(Amplia.k, gasto / (m * L))

    @staticmethod
    def precisa(m, L):
        import torch
        return (torch.cuda.memory_allocated() + Amplia.k * m * L) / 2 ** 20 + Teto.ctx     # MiB que o nvidia-smi vai ver do treino

    @staticmethod
    def muda(n, motivo):
        import torch
        if n == Amplia.nivel: return
        de = Amplia.degraus[Amplia.nivel]; Amplia.nivel = n
        if Amplia.degraus[n] < de: Amplia.desceu = time.time()
        gc.collect(); torch.cuda.empty_cache()       # devolve à placa o que o degrau anterior segurava
        Amplia.log('MICRO-LOTE %s %d -> %d (%s) | teto %d MiB, outros %d MiB | %s' % (
            'SOBE' if Amplia.degraus[n] > de else 'DESCE', de, Amplia.degraus[n], motivo, Teto.teto, Teto.outros, sistema(Teto.txt)))

    @staticmethod
    def escolhe(L):
        d = Amplia.degraus
        if Modo.leve or Teto.aperto: Amplia.muda(0, 'modo leve/aperto: só o primeiro degrau')
        elif Teto.lotada: Amplia.muda(0, 'placa LOTADA: outro programa ocupou')
        elif Amplia.k:
            n = Amplia.nivel
            while n > 0 and Amplia.precisa(d[n], L) > Teto.livre: n -= 1
            if n < Amplia.nivel: Amplia.muda(n, 'outro programa ocupou: o degrau %d precisaria %d MiB' % (d[Amplia.nivel], Amplia.precisa(d[Amplia.nivel], L)))
            elif n + 1 < len(d) and time.time() - Amplia.desceu >= Amplia.espera and Amplia.precisa(d[n + 1], L) + Teto.cheia <= Teto.livre:
                Amplia.muda(n + 1, 'placa livre: o degrau %d precisa %d MiB' % (d[n + 1], Amplia.precisa(d[n + 1], L)))
        return d[Amplia.nivel]



# ---------------- o material ----------------
def _decisao(f):
    """o número que ela deu para a situação: a mais próxima, se bate; senão 0 (a mesma conta da aula e da conversa)"""
    return str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0'


def _candidatas(q):
    """{o número: o assunto} das candidatas de uma pergunta da situação"""
    return {n: t.strip() for n, t in re.findall(r'\[(\d)\] \S+ — ([^\n(]+)', q['frase'])}


def _alvo_situacao(q, f):
    """A CORREÇÃO: a resposta certa no formulário, a partir do que ela respondeu (f) e do gabarito (q). Acertou → fica como ela escreveu.
    Errou → a correção inteira, coerente do começo ao fim (o assunto do pedido · o assunto da candidata · se é o mesmo), com os assuntos de verdade. None = sem o que aproveitar (resposta ilegível num 'nenhuma')."""
    certa, g = q['certa']['assunto'], q['gabarito']['numero']; campos = ('interpretacao', 'assunto_do_pedido', 'mais_proxima', 'assunto_da_candidata', 'mesmo_assunto', 'bate')
    ok = all(isinstance(f.get(k), str) for k in campos)
    if ok and _decisao(f) == g: return {k: f[k] for k in campos}
    if g == '0':   # forçou uma situação que não é a dele: a correção mostra O PORQUÊ (dono 17/12 17:00 "ensinando que isso tá certo sem ensinar o porquê… é emendo" · 19:22 "já virar aula") — o que o cliente quer de verdade ao lado do que a candidata dela trata; antes ficava a leitura dela (a que a fez dizer sim) só com o fim trocado
        return {'interpretacao': certa[:140], 'assunto_do_pedido': certa[:60], 'mais_proxima': f['mais_proxima'], 'assunto_da_candidata': _candidatas(q)[f['mais_proxima']][:60], 'mesmo_assunto': 'nada em comum', 'bate': 'não'} if ok else None
    if ok and f['mais_proxima'] == g: return dict({k: f[k] for k in campos}, mesmo_assunto=certa[:70], bate='sim')   # achou a certa e não confiou
    return {'interpretacao': certa[:140], 'assunto_do_pedido': certa[:60], 'mais_proxima': g, 'assunto_da_candidata': certa[:60], 'mesmo_assunto': certa[:70], 'bate': 'sim'}


def _na_tela(q, f):
    """a pergunta e a resposta como a Central Stella mostra (ao_vivo; aprovado 17/12 17:44): nesta matéria a resposta é um LIVRO — o assunto da
    candidata escolhida, ou "nenhum livro serve" —, não o número dele"""
    C = _candidatas(q); nome = lambda n: C.get(n) or 'nenhum livro serve'
    return dict(q, gabarito={'livro': nome(q['gabarito']['numero'])}), {'livro': nome(_decisao(f))}


def _rotulos(parte): return os.path.join(SAIDA, 'rotulos-%s.jsonl' % parte)


def perguntas(parte):
    """→ [(a pergunta, a resposta certa no formulário)] desta parte ('treino' | 'prova') da matéria em curso"""
    import supergerar
    if MATERIA == 'lingua-real':
        return [(x['frase'], {'frase_limpa': x['gabarito']['frase_limpa'], 'duvida': ''}) for x in supergerar.gerar_real(10 ** 6, COLHEITA, semente={'treino': 1, 'prova': 2}[parte], parte=parte)]
    R = [json.loads(l) for l in open(_rotulos(parte), encoding='utf-8')]   # situacao: as perguntas respondidas por ela (rotula)
    return [(q['frase'], a) for q, a in ((q, _alvo_situacao(q, q['resposta'])) for q in R) if a]


def rotula(a):
    """A AULA COM CORREÇÃO (matérias com 'rotulos'): o maior responde, com o livro e o formulário da aula (os mesmos da conversa), as perguntas
    do treino e da prova guardada; cada resposta fica em rotulos-<parte>.jsonl com o gabarito. Retoma de onde parou. Contada ao app (ao_vivo)."""
    import supergerar, ao_vivo
    from intelecto import maior
    log = Log(os.path.join(SAIDA, 'rotula.log')); n = MATERIAS[MATERIA].get('rotulos')
    if not n: log('a matéria %s não pede aula com correção: nada a fazer' % MATERIA); return
    livro, forma = maior.aula(MATERIA); au = _aula()
    Q = {p: supergerar.gerar_situacao(n[p], COLHEITA, semente={'treino': 1, 'prova': 2}[p], livro=livro, parte=p) for p in ('treino', 'prova')}
    comum = {q['frase'].split('\n')[1] for q in Q['treino']} & {q['frase'].split('\n')[1] for q in Q['prova']}
    assert not comum, 'a prova vazou para o treino'
    with maior.ligado(log) as anota:
        for p in ('treino', 'prova'):
            feitas = {json.loads(l)['frase'] for l in open(_rotulos(p), encoding='utf-8')} if os.path.exists(_rotulos(p)) else set()
            falta = [q for q in Q[p] if q['frase'] not in feitas]
            log('==== aula com correção (%s, %s): %d perguntas, %d já respondidas, faltam %d' % (MATERIA, p, len(Q[p]), len(feitas), len(falta)))
            if not falta: continue
            if os.path.exists(os.path.join(SAIDA, 'exemplos.pt')): os.replace(os.path.join(SAIDA, 'exemplos.pt'), os.path.join(SAIDA, 'exemplos-antes-%s.pt' % time.strftime('%Y%m%d-%H%M%S')))   # o material mudou: os exemplos são refeitos
            vivo = ao_vivo.Aula(MATERIA, au.get('aula'), len(falta), log); certas = 0
            try:
                with open(_rotulos(p), 'a', encoding='utf-8') as sai:
                    for k, q in enumerate(falta):
                        vivo.pergunta(q); f, seg, _n, _t = anota(livro, q['frase'], forma, 300); certo = _decisao(f) == q['gabarito']['numero']; certas += certo
                        sai.write(json.dumps(dict(q, resposta=f, s=seg), ensure_ascii=False) + '\n'); sai.flush(); vivo.resposta(*_na_tela(q, f), certo)
                        if (k + 1) % 100 == 0: log('%d de %d · certas %d (%.1f%%) · %.2f s a última' % (k + 1, len(falta), certas, 100.0 * certas / (k + 1), seg))
            finally: vivo.fim()
    for p in ('treino', 'prova'):
        R = [json.loads(l) for l in open(_rotulos(p), encoding='utf-8')]; c = lambda t: [q for q in R if q['pedido'] == t]
        ac = lambda L: sum(_decisao(q['resposta']) == q['gabarito']['numero'] for q in L)
        log('NOTA ANTES DO TREINO (%s, com o livro): %d de %d certas (%.1f%%) · a situação estava na lista: %d de %d · não estava: %d de %d · sem o que aproveitar: %d' % (
            p, ac(R), len(R), 100.0 * ac(R) / max(1, len(R)), ac(c('achou')), len(c('achou')), ac(c('nenhuma')), len(c('nenhuma')), sum(_alvo_situacao(q, q['resposta']) is None for q in R)))


def nota(a):
    """A NOTA DE VERDADE do LoRA treinado (o melhor ponto, SAIDA/treino/melhor), ainda na escola: as perguntas da prova guardada (as que o treino
    nunca viu) respondidas duas vezes pelo MESMO servidor, com o livro e o formulário da aula (como na conversa) — SEM o LoRA e COM ele, em cada DOSE pedida
    (--doses 0.25,0.5,1: quanto do LoRA entra na resposta). Dá as duas notas de cada dose: NÃO ESQUECEU e APRENDEU. --parte treino: as mesmas
    duas notas nas perguntas que ela ESTUDOU (a lista do que ela já acertava: aqui esquecer é perder o que estava guardado). --livro fechado:
    a pergunta chega como no TREINO (só o pedido da aula, sem o livro — `dados`): mede se o esquecimento vem de treinar de livro fechado e
    responder de livro aberto (17/12 16:17). Liga um servidor só
    para isto, numa porta ao lado (o da conversa não é mexido nem carrega este LoRA), e o desliga ao sair."""
    from intelecto import maior
    log = Log(os.path.join(a.saida, 'nota.log')); melhor = os.path.join(a.saida, 'melhor'); gg = os.path.join(a.saida, MATERIA + '.gguf')
    if not os.path.exists(gg) or os.path.getmtime(gg) < os.path.getmtime(os.path.join(melhor, 'adapter_model.safetensors')):
        r = subprocess.run([sys.executable, casa.pc_ferramenta('intelecto', 'llama-cpp', 'convert_lora_to_gguf.py'), '--base', GEMMA, '--outfile', gg, '--outtype', 'f16', melhor], capture_output=True, text=True)
        log('o LoRA virou .gguf (%s): código %s\n%s' % (gg, r.returncode, (r.stdout + r.stderr)[-1500:]))
        if r.returncode or not os.path.exists(gg): sys.exit('não consegui converter o LoRA')
    Q = [json.loads(l) for l in open(_rotulos(a.parte), encoding='utf-8')][:a.n]; livro, forma = maior.aula(MATERIA); espera_o_maior(log)
    if a.livro == 'fechado': livro = _aula()['pedido']
    log('==== a nota do LoRA nas perguntas de: %s (%d), livro %s%s' % (a.parte, len(Q), a.livro, ' — A LISTA DO QUE ELA ESTUDOU: o que ela já acertava tem de continuar certo (dono 17/12 14:34: a memória guarda o que ela sabe; o treino novo não pode esquecer a lista)' if a.parte == 'treino' else ''))
    doses = [float(x) for x in (a.doses or '1').split(',')]; vezes = [('sem', 0.0)] + [('dose %g' % d, d) for d in doses]; R = {v: [] for v, _ in vezes}
    import ao_vivo; vivo = ao_vivo.Aula(MATERIA, 'Prova: ' + str(_aula().get('aula') or MATERIA), len(Q) * len(vezes), log, faz='prova')   # a tela mostra o que ela faz, pergunta a pergunta (17/12)
    with maior.ligado(log, porta=maior.PORTA + 1, escola={MATERIA: gg}) as anota:
        c = maior.carregados(maior.PORTA + 1); log('LoRAs neste servidor: %s' % c)
        if MATERIA not in c: sys.exit('o servidor não carregou o LoRA da matéria')
        for vez, d in vezes:
            t = time.time()
            for k, q in enumerate(Q):
                vivo.pergunta(q); f, seg, _n, mais = anota(livro, q['frase'], forma, 300, lora=MATERIA if d else None, dose=d); certo = _decisao(f) == q['gabarito']['numero']
                R[vez].append(dict(resposta=f, s=seg, certo=certo)); vivo.resposta(*_na_tela(q, f), certo)
            log('%s: %d perguntas em %.0f s · certas %d' % (vez, len(Q), time.time() - t, sum(x['certo'] for x in R[vez])))
    vivo.fim()
    json.dump([dict(frase=q['frase'], gabarito=q['gabarito'], pedido=q['pedido'], **{v: R[v][i] for v, _ in vezes}) for i, q in enumerate(Q)],
              open(os.path.join(a.saida, 'nota-%s-%s%s.json' % (a.parte, time.strftime('%Y%m%d-%H%M'), '-livro-fechado' if a.livro == 'fechado' else '')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    def conta(vez, tipo=None): L = [R[vez][i]['certo'] for i, q in enumerate(Q) if tipo in (None, q['pedido'])]; return '%d de %d' % (sum(L), len(L))
    for vez, d in vezes:   # as DUAS notas de cada dose (dono 16/12: a prova em duas partes): NÃO ESQUECEU (das que acertava sem o LoRA, quantas segue acertando) e APRENDEU (das que errava, quantas passou a acertar)
        sabia = [i for i, x in enumerate(R['sem']) if x['certo']]; errava = [i for i, x in enumerate(R['sem']) if not x['certo']]
        log('NOTA %s: %s certas · a situação estava na lista: %s · não estava: %s%s' % (vez.upper(), conta(vez), conta(vez, 'achou'), conta(vez, 'nenhuma'),
            '' if not d else ' | NÃO ESQUECEU %d de %d (esqueceu %d) · APRENDEU %d de %d' % (sum(R[vez][i]['certo'] for i in sabia), len(sabia), sum(not R[vez][i]['certo'] for i in sabia), sum(R[vez][i]['certo'] for i in errava), len(errava))))


def nao_e(a):
    """A EXPERIÊNCIA DO "NÃO É" (dono 17/12 17:07–17:11: ela aprende o veredito sem o PORQUÊ; "vamos experimentar, com uma amostra pequena").
    A gaveta "o que não é" de cada ficha da memória está vazia (0 de 9.279) e a porta dela já existe (memoria/aprende: "entendeu errado" → a
    frase vai para o "não é" da ficha escolhida). Aqui, SEM treino e sem tocar na memória: (1) a gaveta de mentira é enchida pela mesma regra,
    com os erros dela na aula com correção — as perguntas DEPOIS das --n primeiras em que ela disse "serve" para o livro errado; (2) as --n
    primeiras são refeitas com cada candidata mostrando o seu "não é" (até 2 falas, nunca a própria fala da pergunta); (3) a nota de antes ×
    depois só nas perguntas em que alguma candidata ganhou "não é" (as outras não mudam: o maior responde igual a mesma pergunta)."""
    from intelecto import maior
    log = Log(os.path.join(a.saida, 'nao-e.log')); R = [json.loads(l) for l in open(_rotulos('treino'), encoding='utf-8')]; N = a.n or 500
    cand = lambda q: dict(re.findall(r'\[(\d)\] (\S+) — ', q['frase'])); fala = lambda q: re.search(r'cliente: (.*)', q['frase']).group(1).strip(); G = {}
    for q in R[N:]:
        f = q['resposta']
        if f.get('bate') == 'sim' and _decisao(f) != q['gabarito']['numero']: G.setdefault(cand(q)[f['mais_proxima']], []).append((fala(q), q['certa']['situacao']))
    def com(q):
        """a pergunta com o "não é" das candidatas → (a pergunta nova, [(situação, a fala, é da mesma situação da pergunta?)])"""
        L = q['frase'].split('\n'); usou = []
        for i, l in enumerate(L):
            m = re.match(r'\[(\d)\] (\S+) — ', l); ne = [x for x in G.get(m.group(2), []) if x[0].lower() != fala(q).lower()][-2:] if m else []
            if ne: L[i] = l + ' (NÃO é desta: %s)' % ' · '.join('"%s"' % x[0] for x in ne); usou += [(m.group(2), x[0], x[1] == q['certa']['situacao']) for x in ne]
        return '\n'.join(L) + ('\n\n("NÃO é desta" = falas parecidas que já foram conferidas e não são daquela situação.)' if usou else ''), usou
    Q = [(q, *com(q)) for q in R[:N]]; Q = [x for x in Q if x[2]]; livro, forma = maior.aula(MATERIA); espera_o_maior(log)
    log('==== a experiência do "não é": a gaveta tem %d fichas (%d falas) vindas de %d perguntas · das %d primeiras, %d têm candidata com "não é"' % (len(G), sum(len(v) for v in G.values()), len(R) - N, N, len(Q)))
    log('uma pergunta como ela vai ler:\n' + Q[0][1])
    import ao_vivo; vivo = ao_vivo.Aula(MATERIA, 'Prova: o que não é', 2 * len(Q), log, faz='prova'); S = []
    with maior.ligado(log, porta=maior.PORTA + 1) as anota:
        for vez in (0, 1):
            for q, nova, usou in Q:
                p = dict(q, frase=nova if vez else q['frase']); vivo.pergunta(p); f = anota(livro, p['frase'], forma, 300)[0]; certo = _decisao(f) == q['gabarito']['numero']
                S.append(dict(vez=vez, frase=p['frase'], gabarito=q['gabarito'], pedido=q['pedido'], certa=q['certa'], usou=usou, resposta=f, certo=certo)); vivo.resposta(*_na_tela(p, f), certo)
    vivo.fim(); json.dump(S, open(os.path.join(a.saida, 'nao-e-%s.json' % time.strftime('%Y%m%d-%H%M')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    A, D = S[:len(Q)], S[len(Q):]
    def nota(nome, sel):
        I = [i for i in range(len(Q)) if sel(A[i])]; sabia = [i for i in I if A[i]['certo']]
        log('%s: %d perguntas · antes %d certas · depois %d | NÃO ESQUECEU %d de %d (esqueceu %d) · APRENDEU %d de %d' % (nome, len(I), len(sabia), sum(D[i]['certo'] for i in I),
            sum(D[i]['certo'] for i in sabia), len(sabia), sum(not D[i]['certo'] for i in sabia), sum(D[i]['certo'] for i in I if not A[i]['certo']), len(I) - len(sabia)))
    nota('TODAS', lambda x: True); nota('nenhum livro serve', lambda x: x['pedido'] == 'nenhuma'); nota('um livro serve', lambda x: x['pedido'] == 'achou')
    nota('o "não é" está no livro CERTO (o risco de afastar do certo)', lambda x: x['pedido'] == 'achou' and any(s == x['certa']['situacao'] for s, _, _ in x['usou']))
    nota('o "não é" veio de uma fala da MESMA situação da pergunta', lambda x: any(m for _, _, m in x['usou']))


def _exemplo(tok, x, log=None):
    """(a pergunta, a resposta certa) → (ids, palavras da resposta), no molde de chat do Gemma: system = o PEDIDO da aula · user = a pergunta ·
    modelo = a resposta em JSON"""
    msgs = [{'role': 'system', 'content': _aula()['pedido']}, {'role': 'user', 'content': x[0]}]
    resp = json.dumps(x[1], ensure_ascii=False)
    cheio = tok.apply_chat_template(msgs + [{'role': 'assistant', 'content': resp}], tokenize=False)
    p = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False)
    if not cheio.startswith(p): p = cheio[:cheio.rfind(resp)]
    if log: log('molde de um exemplo (a perda conta só a parte depois de [[RESPOSTA]]):\n' + p + '[[RESPOSTA]]' + cheio[len(p):])
    a = tok(p, add_special_tokens=False)['input_ids']; b = tok(cheio[len(p):], add_special_tokens=False)['input_ids']
    return a + b, len(b)


def _da_recuperacao(log):
    """A AULA DE RECUPERAÇÃO (dono 17/12 18:05: "pegar o que ela esqueceu e reescrever pelo que ela acertou antes"): da prova da lista mais nova
    do treino que vale (nota --parte treino, em SAIDA/treino), as perguntas que ela acertava SEM o treino e errou COM ele → cada uma com a
    resposta que ela mesma deu antes, palavra por palavra (a da própria prova: o mesmo servidor, o mesmo livro)."""
    arq = sorted(a for a in glob.glob(os.path.join(SAIDA, 'treino', 'nota-treino-*.json')) if 'livro-fechado' not in a)[-1]; N = json.load(open(arq, encoding='utf-8'))
    com = [k for k in N[0] if isinstance(N[0][k], dict) and 'certo' in N[0][k]][-1]; campos = ('interpretacao', 'assunto_do_pedido', 'mais_proxima', 'assunto_da_candidata', 'mesmo_assunto', 'bate')
    E = [(q['frase'], {k: q['sem']['resposta'][k] for k in campos}) for q in N if q['sem']['certo'] and not q[com]['certo']]
    log('a recuperação: %d perguntas esquecidas (certas sem o treino, erradas com "%s") de %d, da prova %s' % (len(E), com, len(N), os.path.basename(arq))); return E


def dados(tok, log):
    """Gera (uma vez, guardado em SAIDA/exemplos.pt) cada exemplo do treino e da prova como (ids, palavras da resposta), no molde de chat do
    Gemma: system = o PEDIDO da aula · user = a pergunta · modelo = a resposta certa em JSON. A perda conta só a resposta. Exemplo acima de
    SEQ_MAX é descartado (contado no log)."""
    import torch, zlib
    arq = os.path.join(SAIDA, 'exemplos.pt'); tr, pv = perguntas('treino'), perguntas('prova')
    marca = zlib.crc32(json.dumps([_aula()['pedido'], tr, pv], ensure_ascii=False).encode())   # do que os exemplos foram feitos: mudou a pergunta, a correção (_alvo_situacao) ou o pedido da aula → são refeitos (antes o arquivo antigo valia para sempre)
    if os.path.exists(arq):
        d = torch.load(arq)
        if d.get('marca') == marca: return d
        os.replace(arq, os.path.join(SAIDA, 'exemplos-antes-%s.pt' % time.strftime('%Y%m%d-%H%M%S'))); log('dados: o material mudou — os exemplos são refeitos (os de antes ficam guardados ao lado)')
    comum = {u for u, _ in tr} & {u for u, _ in pv}
    log('dados (%s): treino %d exemplos, prova %d exemplos, perguntas em comum %d' % (MATERIA, len(tr), len(pv), len(comum)))
    assert not comum, 'a prova vazou para o treino'

    def lista(lst, nome):
        todos = [_exemplo(tok, x, log if k == 0 and nome == 'treino' else None) for k, x in enumerate(lst)]
        fica = [(torch.tensor(ids, dtype=torch.int32), nb) for ids, nb in todos if len(ids) <= SEQ_MAX]
        s = sorted(len(ids) for ids, _ in todos)
        log('dados: %s %d exemplos (tokens: mediana %d, maior %d), %d acima de %d tokens DESCARTADOS, ficam %d' % (nome, len(todos), s[len(s) // 2], s[-1], len(todos) - len(fica), SEQ_MAX, len(fica)))
        return fica
    d = {'treino': lista(tr, 'treino'), 'prova': lista(pv, 'prova'), 'marca': marca}
    torch.save(d, arq); return d


# ---------------- o modelo e o modo leve ----------------
class Modo:
    leve = False; w32 = None; emb = None; head = None; pad = 0


def preparar_modo(m, log):
    """Prende a tabela de palavras (embed_tokens = lm_head, amarradas) a duas formas de rodar: na placa (normal) ou na CPU (leve)."""
    import torch, types
    import torch.nn.functional as F
    from accelerate.hooks import remove_hook_from_module
    emb, head = m.model.language_model.embed_tokens, m.lm_head
    log('embed_tokens e lm_head amarradas (o mesmo peso):', emb.weight is head.weight)
    for x in (emb, head): remove_hook_from_module(x)
    Modo.emb, Modo.head = emb, head
    Modo.w32 = emb.weight.detach().to('cpu', torch.float32)        # cópia da RAM (2,7 GB) que o modo leve usa
    Modo.pad = m.config.get_text_config().pad_token_id
    escala = torch.tensor(emb.scalar_embed_scale, dtype=torch.bfloat16)

    def f_emb(self, ids):
        if not Modo.leve: return F.embedding(ids, self.weight) * self.embed_scale.to(self.weight.dtype)
        return (F.embedding(ids.cpu(), Modo.w32).to(torch.bfloat16) * escala).to(ids.device)

    def f_head(self, h):
        if not Modo.leve: return F.linear(h, self.weight)
        return F.linear(h.to('cpu', torch.float32), Modo.w32).to(h.device, torch.bfloat16)
    emb.forward = types.MethodType(f_emb, emb); head.forward = types.MethodType(f_head, head)


def vai_leve(log, motivo):
    import torch
    if Modo.leve: return
    pad = Modo.pad   # o Gemma lê a linha do PAD direto do peso (modeling_gemma4: pad_embedding); só ela fica na placa
    antes = torch.cuda.memory_allocated()
    Modo.emb.weight.data = Modo.w32[:pad + 1].to('cuda', torch.bfloat16); Modo.leve = True
    gc.collect(); torch.cuda.empty_cache()
    Teto.lixo = (torch.cuda.memory_reserved() - torch.cuda.memory_allocated()) >> 20
    log('MODO LEVE (c): %s | a tabela de palavras foi para a RAM, a saída roda na CPU | alocado %s -> %s GB (reservado que não volta: %d MiB)' % (
        motivo, gb(antes), gb(torch.cuda.memory_allocated()), Teto.lixo))

def vai_normal(log, motivo):
    import torch
    try: Modo.emb.weight.data = Modo.w32.to('cuda', torch.bfloat16)
    except torch.cuda.OutOfMemoryError:
        gc.collect(); torch.cuda.empty_cache(); log('tentou voltar ao normal, ainda falta memória: segue LEVE'); return False
    Modo.leve = False; Teto.lixo = 0          # o reservado que sobrava do leve voltou a ser usado pela tabela
    log('VOLTA AO NORMAL: %s | alocado %s GB | %s' % (motivo, gb(torch.cuda.memory_allocated()), sistema()))
    return True


def carregar(log):
    """o Gemma em 4 bits SÓ com o texto na placa (as torres de imagem e som e a tabela embed_tokens_per_layer ficam na memória do PC) + o LoRA
    (r=16 em q/k/v/o) por cima, o único que treina."""
    import torch
    from transformers import AutoModelForImageTextToText, BitsAndBytesConfig, AutoConfig
    from accelerate import init_empty_weights
    from accelerate.hooks import remove_hook_from_module
    from safetensors import safe_open
    with init_empty_weights(): vazio = AutoModelForImageTextToText.from_config(AutoConfig.from_pretrained(GEMMA))
    dm = {n: 0 for n, _ in vazio.named_children() if n != 'model'}
    dm.update({'model.' + n: 0 for n, _ in vazio.model.named_children() if n != 'language_model'})
    dm.update({'model.language_model.' + n: 0 for n, _ in vazio.model.language_model.named_children()})
    dm.update({c: 'cpu' for c in ('model.vision_tower', 'model.audio_tower', 'model.embed_vision', 'model.embed_audio', 'model.language_model.embed_tokens_per_layer')})
    bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_compute_dtype=torch.bfloat16, llm_int8_enable_fp32_cpu_offload=True,
                             llm_int8_skip_modules=['vision_tower', 'audio_tower', 'embed_vision', 'embed_audio', 'embed_tokens_per_layer', 'lm_head'])
    t0 = time.time(); m = AutoModelForImageTextToText.from_pretrained(GEMMA, quantization_config=bnb, device_map=dm, dtype=torch.bfloat16)
    log('Gemma carregado em %.1f s' % (time.time() - t0))

    class PleNaCPU(torch.nn.Module):
        """embed_tokens_per_layer de verdade na CPU (sem o gancho de offload do accelerate, que traria os 5,25 GB para a placa a cada passo):
        busca na CPU e devolve só o resultado (poucos MB) para a placa."""
        def __init__(self, peso, escala, destino): super().__init__(); self.register_buffer('w', peso, persistent=False); self.escala = escala; self.destino = destino
        def forward(self, input_ids): return (torch.nn.functional.embedding(input_ids.to('cpu'), self.w) * self.escala).to(self.destino)
    lm = m.model.language_model; velho = lm.embed_tokens_per_layer; escala = float(velho.scalar_embed_scale); remove_hook_from_module(velho)
    with safe_open(os.path.join(GEMMA, 'model.safetensors'), 'pt', device='cpu') as f: w = f.get_tensor('model.language_model.embed_tokens_per_layer.weight')
    lm.embed_tokens_per_layer = PleNaCPU(w, torch.tensor(escala, dtype=w.dtype), torch.device('cuda:0')); del velho
    m.config.use_cache = False
    for p in m.parameters(): p.requires_grad_(False)
    preparar_modo(m, log)
    m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant': False})
    m.enable_input_require_grads()     # sem prepare_model_for_kbit_training (estoura a placa: passo 2 de 16/12)
    from peft import LoraConfig, get_peft_model
    pm = get_peft_model(m, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, bias='none', task_type='CAUSAL_LM',
                                      target_modules=r'.*language_model.*\.(q_proj|k_proj|v_proj|o_proj)'))
    log('LoRA r=16 q/k/v/o: %d parâmetros treináveis | placa alocado %s GB | %s' % (
        sum(p.numel() for p in pm.parameters() if p.requires_grad), gb(torch.cuda.memory_allocated()), sistema()))
    return pm


def vivos(n=6):
    """o que está VIVO na placa, somado por forma (o que explica a memória que não voltou depois de uma falta de memória)"""
    import torch
    S = {}
    for o in gc.get_objects():
        try:
            if isinstance(o, torch.Tensor) and o.is_cuda: k = (tuple(o.shape), str(o.dtype).replace('torch.', ''), bool(o.requires_grad), o.grad_fn is not None); S[k] = S.get(k, [0, 0]); S[k][0] += 1; S[k][1] += o.numel() * o.element_size()
        except Exception: pass
    return ' · '.join('%dx %s %s%s%s = %d MiB' % (c, f, t, ' treina' if r else '', ' conta' if g else '', b >> 20) for (f, t, r, g), (c, b) in sorted(S.items(), key=lambda x: -x[1][1])[:n])


def espera_o_maior(log):
    """Quando o treino começa, o plantão tira o Intelecto maior da placa (desliga e liga no processador, ~20 s). A conta da placa (Teto: o que os OUTROS
    usam) parte de uma medida antes e outra depois de carregar o Gemma, e só vale se os outros não mudarem no meio: espera a troca acabar.
    → o tamanho com que ele ficou (se alguém conversa, fica inteiro: segue assim)."""
    from intelecto import maior
    for _ in range(18):
        c = maior.camadas() if maior.vivo() else None
        if c == maior.FORA: break
        time.sleep(5)
    log('o Intelecto maior antes de carregar: %s camadas na placa (%s)' % (c, 'fora da placa' if c == maior.FORA else 'não saiu da placa em 90 s: sigo com ele como está'))
    return c


def perda(pm, ex):
    """Um micro-lote de exemplos (ids, palavras da resposta), preenchido À ESQUERDA com o PAD até o maior: as respostas
    terminam todas na última posição, e o modelo só calcula a saída nas R últimas (R = a maior resposta).
    Devolve a soma da perda nas palavras da resposta, quantas são e as posições (reais, preenchidas)."""
    import torch
    import torch.nn.functional as F
    L = max(len(x) for x, _ in ex); R = max(nb for _, nb in ex)
    ids = torch.full((len(ex), L), Modo.pad, dtype=torch.long); am = torch.zeros((len(ex), L), dtype=torch.long)
    for i, (x, _) in enumerate(ex): ids[i, L - len(x):] = x.long(); am[i, L - len(x):] = 1
    pos = (am.cumsum(1) - 1).clamp(min=0)                               # posição de cada palavra no SEU exemplo
    vale = torch.arange(R)[None] >= (R - torch.tensor([nb for _, nb in ex]))[:, None]    # [B, R]: é palavra da resposta
    ids, am, pos, vale = ids.cuda(), am.cuda(), pos.cuda(), vale.cuda()
    with torch.autocast('cuda', dtype=torch.bfloat16):
        out = pm(input_ids=ids, attention_mask=am, position_ids=pos, logits_to_keep=torch.arange(L - 1 - R, L - 1, device='cuda'), use_cache=False)
    return F.cross_entropy(out.logits[vale].float(), ids[:, L - R:][vale], reduction='sum'), int(vale.sum()), (int(am.sum()), am.numel())



def treina(a):
    import torch, psutil
    from peft import get_peft_model_state_dict, set_peft_model_state_dict
    os.makedirs(a.saida, exist_ok=True); log = Log(a.log or os.path.join(a.saida, 'treino.log')); Amplia.log = log; Amplia.espera = a.volta_seg
    eu = psutil.Process(); eu.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS); psutil.cpu_percent(None)
    if a.micro_fixo: Amplia.degraus = MICROS[:1]
    log('==== a matéria: %s' % MATERIA)
    log('==== abre (pid %d) saida=%s | UM exemplo por sequência (teto %d) | LOTE %d exemplos (lote efetivo fixo) | degraus do micro-lote %s | LR %g EPOCAS %d | avalia a cada %d passos em %d exemplos da prova | salva a cada %.2f min | volta-seg %d' % (
        os.getpid(), a.saida, SEQ_MAX, LOTE, Amplia.degraus, LR, EPOCAS, a.avalia, a.n_prova, a.salva_min, a.volta_seg))
    log('PRIORIDADE de CPU lida de volta: %s (BELOW_NORMAL=%d, NORMAL=%d) -> %s' % (eu.nice(), psutil.BELOW_NORMAL_PRIORITY_CLASS, psutil.NORMAL_PRIORITY_CLASS,
        'BAIXA aplicada' if eu.nice() == psutil.BELOW_NORMAL_PRIORITY_CLASS else 'NÃO APLICADA'))
    from intelecto import maior
    tamanho = espera_o_maior(log); Teto.base = smi_mib(); log('antes de carregar:', sistema())
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(GEMMA)
    d = dados(tok, log); tr = d['treino']
    if a.recupera:
        tr = [(torch.tensor(ids, dtype=torch.int32), nb) for ids, nb in (_exemplo(tok, x) for x in _da_recuperacao(log)) if len(ids) <= SEQ_MAX]
    pv = sorted(d['prova'][:a.n_prova], key=lambda e: -len(e[0]))
    pm = carregar(log); pm.train()
    torch.cuda.synchronize(); torch.cuda.empty_cache()
    Teto.total = torch.cuda.get_device_properties(0).total_memory >> 20
    if (maior.camadas() if maior.vivo() else None) != tamanho:   # o Intelecto mudou de tamanho enquanto o Gemma carregava: a conta dos outros sairia errada
        log('o Intelecto maior mudou de tamanho durante a carga: a conta da placa não vale; saio e o vigia abre de novo'); sys.exit(3)
    Teto.ctx = max(0, smi_mib() - Teto.base - (torch.cuda.memory_reserved() >> 20)); Teto.ajusta()
    log('teto da placa: total %d MiB, outros programas %d MiB, contexto do treino %d MiB, folga %d MiB -> teto %d MiB' % (Teto.total, Teto.outros, Teto.ctx, Teto.folga, Teto.teto))
    if a.confere:          # o preenchimento não muda a conta: o mesmo micro-lote junto x um exemplo por vez
        ex = sorted(tr[:MICROS[0]], key=lambda e: -len(e[0]))
        with torch.no_grad():
            s1, n1, _ = perda(pm, ex); s2 = sum(perda(pm, [e])[0].item() for e in ex)
        log('CONFERE preenchimento: %d exemplos (de %d a %d tokens) juntos perda %.4f/%d palavras = %.5f | um por vez %.4f = %.5f | diferença %.5f' % (
            len(ex), len(ex[-1][0]), len(ex[0][0]), s1.item(), n1, s1.item() / n1, s2, s2 / n1, abs(s1.item() - s2) / n1))
    params = [p for p in pm.parameters() if p.requires_grad]
    import bitsandbytes as bnb
    opt = bnb.optim.AdamW8bit(params, lr=LR, weight_decay=0.0)
    por_epoca = max(1, len(tr) // LOTE); total = por_epoca * (a.epocas or EPOCAS); aquece = a.aquece or AQUECE
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / aquece) * 0.5 * (1 + math.cos(math.pi * min(s, total) / total)))
    est = {'passo': 0, 'hist': [], 'melhor': None, 'sem_melhora': 0, 'perda': None}
    arq_est = os.path.join(a.saida, 'estado.pt')
    if os.path.exists(arq_est):
        e = torch.load(arq_est, weights_only=False)
        set_peft_model_state_dict(pm, e['lora']); opt.load_state_dict(e['opt']); sched.load_state_dict(e['sched']); est = e['est']
        log('RETOMADO (d) do último ponto: passo %d, perda do passo %s, medidas da prova %s, melhor %s' % (est['passo'], est['perda'], est['hist'], est['melhor']))
    elif a.recupera:   # a recuperação parte do treino que vale (o melhor ponto do treino: o mesmo que a prova da lista mediu)
        from safetensors.torch import load_file
        de = os.path.join(SAIDA, 'treino', 'melhor'); set_peft_model_state_dict(pm, load_file(os.path.join(de, 'adapter_model.safetensors'))); log('a recuperação parte do treino que vale: %s (%s)' % (de, open(os.path.join(de, 'melhor.json')).read()))
    log('treino: %d exemplos = %d passos por época (%d exemplos por passo) x %d épocas = %d passos' % (len(tr), por_epoca, LOTE, EPOCAS, total))

    def salva(porque):
        tmp = arq_est + '.tmp'
        torch.save({'lora': get_peft_model_state_dict(pm), 'opt': opt.state_dict(), 'sched': sched.state_dict(), 'est': est}, tmp)
        os.replace(tmp, arq_est); log('SALVO (d) estado no passo %d, perda %s (%s)' % (est['passo'], est['perda'], porque))

    ultimo_olhar = time.time(); pico_normal = [None]; tempos = {False: [], True: []}

    def micro(ex, n_tok, treinar):
        """Um micro-passo com (b) e (c): nunca perde o passo, nunca morre. None = desceu um degrau: o chamador
        refaz os MESMOS exemplos em pedaços menores."""
        nonlocal ultimo_olhar
        tent = 0; sem_teto = False
        while True:
            Teto.ajusta(sem_teto)
            if Modo.leve and time.time() - ultimo_olhar >= a.volta_seg:      # (c) voltar ao normal?
                ultimo_olhar = time.time()
                livre = Teto.livre * 2 ** 20 - torch.cuda.memory_allocated(); livre_mgi = torch.cuda.mem_get_info()[0]
                precisa = (pico_normal[0] or 6.4 * GB) - torch.cuda.memory_allocated() + 0.3 * GB
                log('olhando a placa (modo leve): outros %d MiB%s, livre pela conta do nvidia-smi %s GB (mem_get_info diz %s GB: no Windows ele não vê os outros programas), o normal precisa %s GB' % (
                    Teto.outros, ' (placa LOTADA)' if Teto.lotada else '', gb(livre), gb(livre_mgi), gb(precisa)))
                if livre >= precisa and not Teto.lotada: Teto.aperto = False; Teto.ajusta(); vai_normal(log, 'a memória livrou')
            t = time.time()
            fixo = torch.cuda.memory_allocated()
            try:
                torch.cuda.reset_peak_memory_stats()
                if treinar:
                    s, n, ocup = perda(pm, ex); (s / n_tok).backward()
                else:
                    with torch.no_grad(): s, n, ocup = perda(pm, ex)
                torch.cuda.synchronize(); dt = time.time() - t
                if not Modo.leve:
                    if Amplia.nivel == 0: pico_normal[0] = max(pico_normal[0] or 0, torch.cuda.max_memory_reserved())   # o que o normal precisa (para voltar do leve)
                    # só micro-passo cheio do degrau em curso: um pedaço menor herda o cache do maior e a conta sairia dobrada
                    if treinar and len(ex) == Amplia.degraus[Amplia.nivel]: Amplia.aprende(len(ex), ocup[1] // len(ex), torch.cuda.max_memory_reserved() - fixo)
                tn = sorted(tempos[False][-50:]); por_ex = dt / len(ex)
                if treinar and not Modo.leve and len(tn) >= 8 and por_ex > 4 * tn[len(tn) // 2] and not Teto.aperto:
                    log('APERTO: micro-passo de %.3f s por exemplo contra %.3f s de costume — o Windows está empurrando a memória da placa (outro programa usando)' % (por_ex, tn[len(tn) // 2]))
                    if Amplia.nivel > 0: Amplia.muda(0, 'micro-passo lento')
                    else: Teto.aperto = True
                if treinar: tempos[Modo.leve].append(por_ex)
                return s.item(), n, dt, ocup
            except torch.cuda.OutOfMemoryError as e:
                erro = str(e).split('\n')[0][:200]
            s = n = None                                       # fora do except: o erro (e o que ele segurava na placa) já foi solto
            for p in params: p.grad = None                     # descarta só ESTE micro-passo
            gc.collect(); torch.cuda.empty_cache(); tent += 1
            if torch.cuda.memory_allocated() - fixo > 200 * 2 ** 20: log('  NÃO VOLTOU depois da falta de memória: alocado %s GB (era %s antes do micro-passo) | vivo na placa: %s' % (gb(torch.cuda.memory_allocated()), gb(fixo), vivos()))
            log('OOM (b) tentativa %d no modo %s, micro-lote %d: %s | outros programas %d MiB, teto %d MiB%s' % (tent, 'LEVE' if Modo.leve else 'normal', len(ex), erro, Teto.outros, Teto.teto, ' (placa LOTADA)' if Teto.lotada else ''))
            if not Modo.leve and Amplia.nivel > 0: Amplia.muda(Amplia.nivel - 1, 'OOM'); return None
            if not Modo.leve and tent >= TENTATIVAS: vai_leve(log, 'OOM %d vezes seguidas' % tent); tent = 0; ultimo_olhar = time.time(); continue
            if Modo.leve and tent >= TENTATIVAS:      # nem o leve cabe no teto: este micro-passo roda sem teto (o Windows empresta RAM; lento, mas não para)
                sem_teto = True; log('LEVE sem teto neste micro-passo: o Windows empresta RAM à placa; segue devagar, sem parar')
            time.sleep(ESPERA)

    def mede_prova():
        pm.eval(); s = n = 0
        for i in range(0, len(pv), MICROS[0]): x, k, _, _ = micro(pv[i:i + MICROS[0]], 1, False); s += x; n += k
        pm.train(); return s / n

    if a.so_mede:          # passo 5: a perda da prova sem treinar (pasta nova = o LoRA nasce zerado = o Gemma base) ou no estado salvo
        t = time.time(); pp = round(mede_prova(), 4)
        log('MEDIDA SÓ (--so-mede) da prova no passo %d: perda %.4f (%d exemplos, %.1f s)%s' % (est['passo'], pp, len(pv), time.time() - t,
            ' — o LoRA zerado = o Gemma BASE' if est['passo'] == 0 else '')); return
    if a.comeca_leve: vai_leve(log, 'pedido --comeca-leve (só para medir)')
    acum = [torch.zeros_like(p, dtype=torch.float32) for p in params]
    ult_salva = time.time(); feitos = 0
    import ao_vivo; vivo = ao_vivo.Aula(MATERIA, ('Recuperação: ' if a.recupera else 'Treino: ') + str(_aula().get('aula') or MATERIA), total, log, faz='recuperacao' if a.recupera else 'treino'); vivo.passo(est['passo'])   # a tela mostra o que ela faz (17/12)
    while est['passo'] < total and est['sem_melhora'] < PACIENCIA and feitos < a.max_passos:
        passo = est['passo']; ep, i0 = divmod(passo, por_epoca)
        ordem = random.Random(1000 + ep).sample(range(len(tr)), len(tr))
        lote = sorted((tr[j] for j in ordem[i0 * LOTE:(i0 + 1) * LOTE]), key=lambda e: -len(e[0]))   # do maior ao menor
        n_tok = sum(nb for _, nb in lote); soma = 0; t0 = time.time(); modos = []; reais = slots = 0; i = k = 0
        while i < len(lote):            # o degrau pode mudar no meio do passo: o que já foi acumulado fica
            m = Amplia.escolhe(len(lote[i][0])); r = micro(lote[i:i + m], n_tok, True)
            if r is None: continue
            x, _, dt, ocup = r; j = i; i = min(i + m, len(lote)); nm = i - j
            soma += x; reais += ocup[0]; slots += ocup[1]; k += 1
            for g, p in zip(acum, params): g += p.grad.float(); p.grad = None       # o acumulado só cresce com micro-passo inteiro
            modos.append('%s%d' % ('L' if Modo.leve else 'N', nm))
            log('  passo %d micro %d [%s] %d exemplos (%d..%d/%d) de %d tokens: %d reais/%d com preenchimento | %.2f s | pico placa %s GB (reservado %s) | outros %d MiB, teto %d MiB%s | %s' % (
                passo + 1, k, 'LEVE' if Modo.leve else 'normal', nm, j + 1, i, len(lote), ocup[1] // nm, ocup[0], ocup[1], dt,
                gb(torch.cuda.max_memory_allocated()), gb(torch.cuda.max_memory_reserved()), Teto.outros, Teto.teto,
                (' (placa LOTADA)' if Teto.lotada else '') + (' APERTO' if Teto.aperto else ''), sistema(Teto.txt)))
        for g, p in zip(acum, params): p.grad = g.to(p.dtype)
        torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); sched.step(); opt.zero_grad(set_to_none=True)
        for g in acum: g.zero_()
        gc.collect(); torch.cuda.empty_cache()           # não segura memória à toa entre passos: a placa é do dono também
        est['passo'] += 1; est['perda'] = round(soma / n_tok, 4); feitos += 1; dtp = time.time() - t0; vivo.passo(est['passo'])
        log('passo %d ok: perda %.4f | %d exemplos, %d tokens de resposta | %.1f s/passo, %.2f exemplos/s | %d micro-passos %s | preenchimento %.1f%% | época %d' % (
            est['passo'], est['perda'], len(lote), n_tok, dtp, len(lote) / dtp, k, ' '.join(modos), 100.0 * (slots - reais) / slots, ep + 1))
        if est['passo'] % a.avalia == 0:
            t = time.time(); pp = round(mede_prova(), 4); est['hist'].append([est['passo'], pp])
            if est['melhor'] is None or pp < est['melhor'][1]:
                est['melhor'] = [est['passo'], pp]; est['sem_melhora'] = 0
                pm.save_pretrained(os.path.join(a.saida, 'melhor'))
                json.dump({'passo': est['passo'], 'perda_prova': pp}, open(os.path.join(a.saida, 'melhor', 'melhor.json'), 'w'))
                log('MEDIDA da prova no passo %d: perda %.4f (%d exemplos, %.1f s) — MELHOR, adaptador guardado em %s' % (est['passo'], pp, len(pv), time.time() - t, os.path.join(a.saida, 'melhor')))
            else:
                est['sem_melhora'] += 1
                log('MEDIDA da prova no passo %d: perda %.4f — sem melhora %d/%d (melhor %s)' % (est['passo'], pp, est['sem_melhora'], PACIENCIA, est['melhor']))
            salva('depois da medida')
        elif time.time() - ult_salva >= a.salva_min * 60: salva('a cada %.2f min' % a.salva_min); ult_salva = time.time()
    md = lambda l: ('%.3f' % (sum(l) / len(l))) if l else '-'
    log('FIM desta rodada: passo %d | micro-passos normal %d (média %s s por exemplo) · leve %d (média %s s por exemplo) | pico normal %s GB | motivo: %s' % (
        est['passo'], len(tempos[False]), md(tempos[False]), len(tempos[True]), md(tempos[True]), gb(pico_normal[0] or 0),
        'parada pela prova (%d sem melhora)' % PACIENCIA if est['sem_melhora'] >= PACIENCIA else 'fim das épocas' if est['passo'] >= total else 'max-passos %d' % a.max_passos))
    if a.recupera and est['passo'] >= total:   # na recuperação quem julga é a prova da LISTA (nota --parte treino), não a perda: o ponto que vale é o último
        pm.save_pretrained(os.path.join(a.saida, 'melhor')); json.dump({'passo': est['passo'], 'perda_treino': est['perda'], 'recuperacao': len(tr)}, open(os.path.join(a.saida, 'melhor', 'melhor.json'), 'w'))
        log('a recuperação acabou: o ponto do passo %d guardado em %s' % (est['passo'], os.path.join(a.saida, 'melhor')))
    vivo.fim()


def vigia(cmd, log):
    """(d) sozinho: abre o treino e, se ele cair (código != 0), abre de novo — ele retoma do estado salvo."""
    quedas = 0
    while True:
        t = subprocess.Popen(cmd); log('vigia: treino aberto (pid %d)' % t.pid); t.wait()
        if t.returncode == 0: log('vigia: treino terminou bem'); return
        quedas += 1; log('vigia: o treino CAIU (código %s, queda %d); abro de novo em 10 s e ele retoma do último salvo' % (t.returncode, quedas))
        if quedas > 50: log('vigia: caiu 50 vezes; paro e espero o dono'); return
        time.sleep(10)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=('rotula', 'treina', 'vigia', 'nota', 'nao_e')); ap.add_argument('materia')
    ap.add_argument('--saida'); ap.add_argument('--log'); ap.add_argument('--max-passos', type=int, default=10 ** 9)
    ap.add_argument('--avalia', type=int, default=25); ap.add_argument('--n-prova', type=int, default=400)
    ap.add_argument('--salva-min', type=float, default=5); ap.add_argument('--volta-seg', type=int, default=60)
    ap.add_argument('--micro-fixo', action='store_true'); ap.add_argument('--confere', action='store_true'); ap.add_argument('--comeca-leve', action='store_true')
    ap.add_argument('--parte', choices=('prova', 'treino'), default='prova'); ap.add_argument('--n', type=int)   # nota: em que perguntas (a prova guardada · a lista do que ela estudou) e quantas (as primeiras n)
    ap.add_argument('--so-mede', action='store_true'); ap.add_argument('--doses')   # nota: as doses do LoRA a medir, separadas por vírgula (1 = inteiro)
    ap.add_argument('--recupera', action='store_true'); ap.add_argument('--epocas', type=int); ap.add_argument('--aquece', type=int)   # treina: a aula de recuperação (as esquecidas da prova da lista, com a resposta de antes), quantas voltas e o aquecimento
    ap.add_argument('--livro', choices=('aberto', 'fechado'), default='aberto')   # nota: a pergunta com o livro (como na conversa) ou só com o pedido (como no treino)
    a = ap.parse_args(); materia(a.materia); a.saida = os.path.join(SAIDA, a.saida or ('recupera' if a.recupera else 'treino'))   # a pasta do treino e da nota dele, dentro da escola da matéria: 'treino' (o que vale) · 'recupera' (--recupera) · o nome dado em --saida (um treino a comparar; caminho inteiro também serve)
    if a.cmd == 'rotula': rotula(a)
    if a.cmd == 'treina': treina(a)
    if a.cmd == 'nota': nota(a)
    if a.cmd == 'nao_e': nao_e(a)
    if a.cmd == 'vigia':     # o jeito de rodar o treino de verdade: cai -> abre de novo -> retoma
        os.makedirs(a.saida, exist_ok=True); vigia([sys.executable, os.path.abspath(__file__), 'treina', a.materia] + sys.argv[3:], Log(os.path.join(a.saida, 'vigia.log')))
