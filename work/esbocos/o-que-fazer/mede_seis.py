# A MEDIDA DE UMA LEITURA SÓ (dono 02/01 11:02: "Pode fazer"): os 6 livros juntos somam 145 mil letras. Só MEDE: não grava na memória dela, não muda ajuste nenhum, e a conversa fica de pé.
#   1 quantos pedaços tem uma letra (o servidor da conversa conta) · 2 na placa, no servidor da conversa, com textos de 10, 20 e 30 mil pedaços: quanto demora ler a primeira vez, ler de novo, e escrever
#   3 quanto de memória pede um contexto maior: o mesmo modelo noutra porta, fora da placa, só até ligar. A saída vai também a central/resultados/mede-seis.log
import sys, os, glob, json, time, subprocess, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central()]
import no_windows
from intelecto import modelo as M

OUTRA, LETRAS_DOS_SEIS = M.PORTA + 5, 145540
SAI = open(os.path.join(casa.pc_central(), 'resultados', 'mede-seis.log'), 'w', encoding='utf-8')
def diz(*a): t = ' '.join(str(x) for x in a); print(t, flush=True); SAI.write(t + '\n'); SAI.flush()


def placa():
    try: return subprocess.run(['nvidia-smi', '--query-gpu=memory.used,memory.total', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception as e: return 'sem resposta (%s)' % e


def conta(t): return len(M._pede(M.PORTA, '/tokenize', {'content': t}, 60)['tokens'])


def na_placa(texto, pedacos):
    livro = texto[:int(pedacos * len(texto) / TOTAL)]; forma = {'type': 'object', 'properties': {'resumo': {'type': 'string', 'maxLength': 400}}, 'required': ['resumo']}; R = []
    for n, pagina in enumerate(('Diga em poucas linhas o que este texto ensina.', 'Diga em poucas linhas a parte mais importante deste texto.')):
        p = M._prompt(M.PORTA, livro, pagina, 60); i = p.find(livro.strip()) + len(livro.strip()); t = time.time()
        if not n: a = M._pede(M.PORTA, '/completion', {'prompt': p[:i], 'id_slot': 3, 'n_predict': 0, 'cache_prompt': True}, 180); diz('  leu a primeira vez em %.1f s' % (time.time() - t)); t = time.time()
        k = M._pede(M.PORTA, '/completion', {'prompt': p, 'id_slot': 3, 'json_schema': forma, 'n_predict': 130, 'temperature': 0, 'cache_prompt': True}, 180).get('timings') or {}
        diz('  pergunta %d: %.1f s ao todo · já sabia %s pedaços, leu %s · escreveu %s, %.0f por segundo' % (n + 1, time.time() - t, k.get('cache_n'), k.get('prompt_n'), k.get('predicted_n'), k.get('predicted_per_second') or 0))


def pede_de_memoria(contexto, vagas):
    """liga fora da placa, só para o servidor dizer quanto o contexto ocupa, e desliga"""
    exe = casa.pc_ferramenta('intelecto', 'llama-cpp', 'llama-server.exe'); pasta = casa.pc_escola('candidatos', M.GERADOR[0], materia='intelecto'); arq = os.path.join(casa.pc_central(), 'resultados', 'mede-seis-servidor.log')
    with open(arq, 'w', encoding='utf-8') as reg:
        p = subprocess.Popen([exe, '-m', no_windows.caminho(os.path.join(pasta, M.GERADOR[1])), '-ngl', '0', '-np', str(vagas), '--kv-unified', '-c', str(contexto), '--no-webui', '--reasoning', 'off', '-v', '--host', '127.0.0.1', '--port', str(OUTRA)], stdout=reg, stderr=subprocess.STDOUT)
        try:
            t = time.time()
            while time.time() - t < 120 and p.poll() is None and not M.vivo(OUTRA, 3): time.sleep(2)
        finally: M.desliga(OUTRA); p.kill()
    for l in open(arq, encoding='utf-8', errors='replace'):
        if any(x in l for x in ('KV buffer size', 'kv_cache: size', 'kv_cache_iswa', 'compute buffer size', 'n_ctx_train', 'model buffer size')): diz('   ', l.strip()[-170:])


if __name__ == '__main__':
    texto = '\n\n'.join(json.load(open(max(glob.glob(os.path.join(d, '*.json'))), encoding='utf-8')).get('livro') or '' for d in sorted(glob.glob(casa.escola('intelecto', 'base', '*'))) if glob.glob(os.path.join(d, '*.json')))
    TOTAL = conta(texto); diz('a placa agora (MiB usados, total):', placa()); diz('%d letras = %d pedaços (%.2f letras cada) · os 6 livros: uns %d pedaços' % (len(texto), TOTAL, len(texto) / TOTAL, LETRAS_DOS_SEIS * TOTAL / len(texto)))
    for n in (10000, 20000, 30000): diz('\nNA PLACA, %d pedaços:' % n); na_placa(texto, n)
    diz('\na placa depois:', placa())
    for c, v in ((49152, 4), (65536, 1), (131072, 4)): diz('\nCONTEXTO DE %d, %d vagas:' % (c, v)); pede_de_memoria(c, v)
    diz('\na conversa continua de pé:', M.vivo(prazo=5), '· fim')
