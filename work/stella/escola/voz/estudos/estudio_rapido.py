# O ESTÚDIO MAIS RÁPIDO, SEM TROCAR A VOZ (25/12/2026; o dono quer o nosso sistema, e o defeito dele é a demora): onde vai cada segundo de uma fala no PC, e quanto cai com
# cada mudança. Só mede e grava sons para o dono ouvir às cegas; não muda o estúdio (cerebro/voz/geracao/estudio.py) nem o banco de falas.
#   1 OS NÚCLEOS    a 1ª escuta deixa o processo inteiro com 2 (ouvido/sons.py: ouvidos): quanto custa, e qual é o melhor número
#   2 FALAR         o T3 (25 números por segundo de som) como é, e com os pesos em 8 bits: ler a RAM é o que o segura
#   3 O SOM         o S3Gen com 10 passos (hoje) e com menos, com o áudio-modelo inteiro (7 s refeitos a cada fala) e com um pedaço
#   4 ESCUTAR       as palavras (que a conferência usa), os sons e a língua (uma escuta a mais cada um), o acabamento
#   7 A PLACA       só se sobrar memória com o Intelecto de pé: tempo e memória. O lugar da voz é decisão do dono (16/12: o processador)
#   pedido 'estuda' (matéria voz) → script work/stella/escola/voz/estudos/estudio_rapido.py   args: quantas frases (4) · "placa" para a parte 7
import sys, pathlib; RAIZ = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file())
sys.path.insert(0, str(RAIZ / 'work/stella')); import casa
sys.path.insert(0, str(RAIZ / 'work/stella/cerebro/voz')); import lugares
import os, time, warnings; warnings.filterwarnings('ignore'); os.environ.setdefault('TQDM_DISABLE', '1')
import torch, torchaudio as ta, librosa
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4; COM_PLACA = 'placa' in sys.argv[2:]
F = ['O preço da armação está no catálogo, senhor.', 'Bom dia, senhor. A loja já está aberta.', 'O relatório da reunião já está pronto; quer que eu leia agora?',
     'Hoje a loja vendeu três armações vermelhas e dois óculos de sol, e o estoque já foi atualizado.'][:N]
FORA = casa.pc_escola('estudio-rapido', materia='voz') if os.path.isdir(casa.pc_escola(materia='voz')) else '/tmp/estudio-rapido'; os.makedirs(FORA, exist_ok=True)
NUCLEOS = torch.get_num_threads(); diz = lambda *a: print(*a, flush=True)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
t = time.time(); m = ChatterboxMultilingualTTS.from_pretrained(device='cpu'); diz('ligar o estúdio: %.1f s · núcleos: %d' % (time.time() - t, NUCLEOS))
MODELO = os.path.join(lugares.casa.robo_voz('argus'), 'argus-novo.wav'); m.prepare_conditionals(MODELO, exaggeration=0.5)
T, S = {}, {}; falar, som = m.t3.inference, m.s3gen.inference


def _falar(*a, **k): t = time.time(); r = falar(*a, **k); T['falar'] = time.time() - t; T['n'] = r.shape[-1]; return r
def _som(*a, **k): t = time.time(); r = som(*a, **{**k, **S.get('como', {})}); T['som'] = time.time() - t; S['numeros'] = k['speech_tokens']; return r
m.t3.inference, m.s3gen.inference = _falar, _som


def fala(i, nome, grava=True):
    """a fala como o estúdio a gera (a mesma semente) → os números dela; os tempos ficam em T"""
    torch.manual_seed(1); w = m.generate(F[i], language_id='pt', exaggeration=0.5, cfg_weight=0.5); s = w.shape[-1] / m.sr
    if grava: ta.save(os.path.join(FORA, '%s-%d.wav' % (nome, i)), w.cpu(), m.sr)
    diz('  %-14s frase %d · %.1f s de som · falar %.1f s (%.1f números por s) · som %.1f s · ao todo %.1f s' % (nome, i, s, T['falar'], T['n'] / T['falar'], T['som'], T['falar'] + T['som'])); return S['numeros']


def parte(nome, f):   # uma parte que falha não apaga as outras
    diz(nome)
    try: return f()
    except Exception as e: diz('  FALHOU: %s: %s' % (type(e).__name__, str(e)[:300]))


def nucleos():
    fala(0, 'aquece', False)
    for n in sorted({2, NUCLEOS, NUCLEOS + NUCLEOS // 2, NUCLEOS * 2}): torch.set_num_threads(n); fala(0, 'com %d' % n, False)


y = librosa.load(MODELO, sr=24000)[0]; CURTO = m.s3gen.embed_ref(y[:int(3.6 * 24000)], 24000, device='cpu')


def o_som(A):
    for passos, ref in ((10, None), (6, None), (4, None), (6, CURTO), (4, CURTO), (3, CURTO)):
        q = []
        for i, n in enumerate(A):
            torch.manual_seed(1); t = time.time()
            with torch.inference_mode(): w, _ = som(speech_tokens=n, ref_dict=ref or m.conds.gen, n_cfm_timesteps=passos)
            q.append(time.time() - t); ta.save(os.path.join(FORA, 'som-%d%s-%d.wav' % (passos, '-curto' if ref else '', i)), w.reshape(1, -1).cpu(), 24000)
        diz('  %2d passos%s: %s s' % (passos, ', modelo curto' if ref else '', ' · '.join('%.1f' % x for x in q)))


def oito_bits():
    torch.ao.quantization.quantize_dynamic(m.t3.tfmr, {torch.nn.Linear}, dtype=torch.qint8, inplace=True); fala(0, 'aquece', False)
    for i in range(len(F)): fala(i, 'falar-8bits')


def leve():
    S['como'] = {'ref_dict': CURTO, 'n_cfm_timesteps': 5}
    for i in range(len(F)): fala(i, 'leve')


def escutar():
    import sons, shutil, estudio
    o = sons.ouvidos(); arq = os.path.join(FORA, 'hoje-0.wav'); yy = librosa.load(arq, sr=16000)[0]
    pal = lambda: o['asr'](yy.copy(), return_timestamps='word', generate_kwargs={'language': 'portuguese', 'task': 'transcribe'})['text']
    sm = lambda: o['m'](o['fe'](yy, sampling_rate=16000, return_tensors='pt').input_values).logits
    def acaba(): shutil.copy(arq, arq + '.x.wav'); estudio.acabamento(arq + '.x.wav'); os.remove(arq + '.x.wav')
    def mede(nome, f, vezes=2):
        for _ in range(vezes):
            t = time.time()
            with torch.no_grad(): r = f()
        diz('  %-34s %.1f s%s' % (nome, time.time() - t, ' · ' + r if isinstance(r, str) else ''))
    for n in (2, NUCLEOS): torch.set_num_threads(n); diz('  com %d núcleos' % n); mede('as palavras', pal); mede('os sons (o estúdio não usa)', sm); mede('a língua (escuta outra vez)', lambda: sons.lingua_ouvida(arq))
    mede('o acabamento', acaba)


def na_placa():
    global m, falar, som
    livre = torch.cuda.mem_get_info()[0] / 2**20; diz('  %d MiB livres' % livre)
    if livre < 3000: return diz('  não cabe agora')
    m = None; import gc; gc.collect(); m = ChatterboxMultilingualTTS.from_pretrained(device='cuda'); falar, som = m.t3.inference, m.s3gen.inference; m.t3.inference, m.s3gen.inference = _falar, _som
    m.prepare_conditionals(MODELO, exaggeration=0.5); S.clear(); fala(0, 'aquece', False)
    for i in range(len(F)): fala(i, 'placa')
    diz('  memória no pico: %d MiB · livres agora: %d MiB' % (torch.cuda.max_memory_reserved() / 2**20, torch.cuda.mem_get_info()[0] / 2**20))


parte('1 · OS NÚCLEOS', nucleos); torch.set_num_threads(NUCLEOS)
A = parte('2 · FALAR', lambda: [fala(i, 'hoje') for i in range(len(F))])
parte('3 · O SOM, com os mesmos números da fala', lambda: o_som(A))
parte('4 · ESCUTAR', escutar); torch.set_num_threads(NUCLEOS)
parte('5 · FALAR, COM OS PESOS EM 8 BITS', oito_bits)
parte('6 · O CONJUNTO LEVE: 8 bits, 5 passos, modelo curto', leve)
if COM_PLACA and torch.cuda.is_available(): parte('7 · A PLACA, com o Intelecto de pé', na_placa)
diz('os sons estão em', FORA)
