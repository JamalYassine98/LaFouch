"""SETOR VOZ do Argus (aprovado 30/11 01:22 + dono 03/12 06:10): a porta de qualidade de toda fala dos robôs.
Uma régua só, a mesma no PC do dono e na nuvem. Dois ouvidos (IA) e um veredito por regra fixa:
  1. SONS  (sons.py): Whisper ouve as palavras; o leitor de fonemas (wav2vec2) ouve os sons de cada palavra
     e compara com a pronúncia esperada (português neutro do Brasil / espanhol paraguaio).
  2. RITMO (ritmo.py): pausas, velocidade e o som de 's', comparados com o ESPELHO NATIVO (espelho.json:
     locutores da Rádio Câmara, CC BY), na mesma medida.
Uso:  python porta.py pedido.json pasta_saida
  pedido = {"audios": [{"arquivo": "x.wav", "texto": "Conferido. Selo dado.", "esperado": "kõfeˈɾidu ˈselu ˈdadu", "lingua": "pt"}]}
  (arquivo relativo = relativo à pasta do pedido)
  {"arquivo": "x.wav", "entender": true} = a fala de uma PESSOA: a mesma régua responde a outra pergunta (regua/confere.py entende:
  idioma, palavras, sotaque, entonação, sentimento — o que ainda não se aprendeu sai só medido, escrito "ainda não aprendeu").
DIVISÕES (desenho aprovado 03/12 22:30): a porta SÓ despacha; a régua mora em regua/confere.py (lugares.py diz onde fica cada coisa).
Sai: pasta_saida/resultado.json  ·  selo = todas as falas passaram em tudo."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lugares
if os.name == 'nt' and not os.environ.get('HF_HOME') and os.path.isdir('D:\\huggingface'):
    os.environ['HF_HOME'] = 'D:\\huggingface'   # os modelos já baixados no PC do dono

def roda(pedido, saida):
    p = json.load(open(pedido, encoding='utf-8-sig')); base = os.path.dirname(os.path.abspath(pedido))
    if p.get('escolhe'):   # a régua ESCOLHE entre versões naturais, não corrige (dono 03/12 21:26–21:33; escolhe.py)
        import escolha; return escolha.roda(p, saida, base)
    if p.get('ensina') or p.get('aprende'):   # o dono ensina a ferramenta pelo ouvido (dono 03/12 23:02; regua/aprende.py)
        import aprende; return aprende.roda(p, saida, base)
    if p.get('medidas'):   # os números do robótico, palavra por palavra (dono 03/12 22:46; regua/medidas.py)
        import medidas; return medidas.roda(p, saida, base)
    if p.get('natural'):   # soa humano? a nota de naturalidade (UTMOS) — dono 03/12 21:30 (natural.py)
        import natural; return natural.roda(p, saida, base)
    if p.get('espelho'):   # o espelho (régua) das pessoas que ficaram na separação do sotaque (espelho_fala.py)
        import espelho_fala; return espelho_fala.roda(p, saida, base)
    if p.get('sotaque'):   # separar o Paraguai do rio da Prata pelo "sh" do ll/y (dono 03/12 20:34; sotaque.py)
        import sotaque; return sotaque.roda(p, saida, base)
    if p.get('prosodia'):  # tempos e desenho do tom pela fala aprovada da mesma frase (dono 03/12 20:09; prosodia.py)
        import prosodia; return prosodia.roda(p, saida, base)
    if p.get('estudo'):    # estudo de uma frase inteira (dono 03/12 19:59): o perfil palavra por palavra e som por som (estudo.py)
        import estudo; return estudo.roda(p, saida, base)
    if p.get('troca'):     # troca de timbre (dono 03/12 17:57): a fala do Brasil com o timbre do Guardião (troca.py)
        import troca; return troca.roda(p, saida, base)
    if p.get('desenho'):   # voz nova por descrição (dono 03/12 16:42): Qwen3-TTS VoiceDesign, no venv dele (desenho.py)
        import desenho; return desenho.roda(p, saida, base)
    if p.get('fala'):   # O ESTÚDIO (dono 10/12 14:11): gera no jeito da voz nova do robô, corta a sobra, a régua confere as palavras → UMA fala (fala.py)
        import fala; return fala.roda(p, saida, base)
    if p.get('chatterbox'):   # fala pelo Chatterbox multilíngue no jeito de um modelo (dono 06/12 15:00; chatterbox_fala.py)
        import chatterbox_fala; return chatterbox_fala.roda(p, saida, base)
    if p.get('fonemas'):   # teste dos FONEMAS (dono 03/12 15:43): gera a frase dos dois jeitos e mede (fonemas.py)
        import fonemas; return fonemas.roda(p, saida)
    os.makedirs(saida, exist_ok=True); t = time.time()
    R = lugares.regua(); res = {'setor': 'voz', 'faixa': R.FAIXA, 'espelho': R.ESP['fonte'], 'falas': []}
    for it in p['audios']:
        try: res['falas'].append(R.entende(it, base) if it.get('entender') else R.confere(it, base))   # a mesma régua, a outra pergunta: entender GENTE
        except Exception as e: res['falas'].append({'arquivo': it.get('arquivo'), 'ok': False, 'problemas': ['não ouviu: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = bool(res['falas']) and all(f['ok'] for f in res['falas'])
    res['estado'] = 'SELO DADO' if res['selo'] else 'SEM SELO'
    res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res


if __name__ == '__main__':
    r = roda(sys.argv[1], sys.argv[2])
    for f in r['falas']: print(('OK  ' if f['ok'] else 'FALHA ') + str(f['arquivo']), *['\n   - ' + x for x in f['problemas']])
    print(r['estado'])
