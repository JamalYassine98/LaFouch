import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# MEDIDA (dono 16/12 19:39–19:40: "deixar a voz mais lenta e ocupar menos espaço" · "sim"; plano: work/esbocos/intelecto-maior-no-cerebro):
# a voz de hoje (o chatterbox-mtl do estúdio, cerebro/voz/geracao/fala.py) consegue morar na RAM e ir à placa só durante o pedido, como o
# cache dos modelos (cerebro/voz/cache.py) já faz para os outros? Quanto da placa ela ocupa, quanto custa ir e voltar, e se ela ainda fala
# depois da ida e volta. SÓ MEDE: não grava fala no banco, não muda nada. Roda como pedido "estuda" (matéria voz, o python das vozes).
import os, json, time, subprocess
sys.path[:0] = [casa.cerebro('voz'), casa.cerebro('voz', 'geracao')]


def placa():
    try: return int(subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=10).stdout.strip().splitlines()[0])
    except Exception: return None


def main():
    import torch, cache, fala, lugares
    R = {'placa_antes_mib': placa()}; diz = lambda k, v: (R.__setitem__(k, v), print('%s: %s' % (k, v), flush=True))
    t = time.time(); m = fala._modelo(); diz('carregar_s', round(time.time() - t, 1)); diz('placa_com_a_voz_mib', placa())
    diz('torch_na_placa_mib', round(torch.cuda.memory_allocated() / 2**20)); diz('o_cache_sabe_mover', cache._rede(m) is not None)
    redes = [k for k, v in vars(m).items() if isinstance(v, torch.nn.Module)]; diz('redes_dentro_dela', redes)
    amostra = os.path.join(lugares.casa.robo_voz('argus'), 'argus-novo.wav'); frase = 'Buenas tardes, señor. Estoy atento.'
    def gera(nome):
        torch.cuda.reset_peak_memory_stats(); t = time.time(); torch.manual_seed(1)
        w = m.generate(frase, language_id='es', audio_prompt_path=amostra, exaggeration=0.5, cfg_weight=0.5)
        diz(nome + '_gerar_s', round(time.time() - t, 1)); diz(nome + '_pico_torch_mib', round(torch.cuda.max_memory_allocated() / 2**20)); diz(nome + '_placa_mib', placa()); diz(nome + '_amostras', int(w.shape[-1]))
    gera('antes')
    def move(para):
        t = time.time()
        for k in redes: getattr(m, k).to(para)
        if hasattr(m, 'device'): m.device = para
        if para == 'cpu': torch.cuda.empty_cache()
        return round(time.time() - t, 1)
    diz('ir_para_a_ram_s', move('cpu')); diz('placa_com_a_voz_na_ram_mib', placa()); diz('torch_na_placa_depois_mib', round(torch.cuda.memory_allocated() / 2**20))
    diz('voltar_para_a_placa_s', move('cuda')); diz('placa_de_volta_mib', placa())
    try: gera('depois')
    except Exception as e: diz('depois_ERRO', '%s: %s' % (type(e).__name__, str(e)[:300]))
    print('TABELA ' + json.dumps(R, ensure_ascii=False), flush=True)


def no_processador():
    """A VOZ GERANDO SÓ NA RAM E NO PROCESSADOR (dono 16/12 19:50: "o gerador de voz PODE usar RAM e processador, eu não ligo"): quanto demora
    uma fala assim — a mesma frase da medida da placa (lá: 6 a 8 s)."""
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    import lugares
    print('processadores: %s · fios do torch: %s · a placa antes: %s MiB' % (os.cpu_count(), torch.get_num_threads(), placa()), flush=True)
    t = time.time(); m = ChatterboxMultilingualTTS.from_pretrained(device='cpu'); print('carregar_no_processador_s: %.1f' % (time.time() - t), flush=True)
    amostra = os.path.join(lugares.casa.robo_voz('argus'), 'argus-novo.wav'); R = []
    for frase in ('Buenas tardes, señor. Estoy atento.', 'Posso levá-lo até lá, senhor.'):
        t = time.time(); torch.manual_seed(1)
        w = m.generate(frase, language_id='es' if 'señor' in frase else 'pt', audio_prompt_path=amostra, exaggeration=0.5, cfg_weight=0.5)
        R.append({'frase': frase, 'gerar_s': round(time.time() - t, 1), 'som_s': round(int(w.shape[-1]) / m.sr, 1)}); print('RESULTADO ' + json.dumps(R[-1], ensure_ascii=False), flush=True)
    print('a placa depois: %s MiB' % placa(), flush=True); print('TABELA ' + json.dumps(R, ensure_ascii=False), flush=True)


if __name__ == '__main__': no_processador() if 'processador' in sys.argv[1:] else main()
