"""O OUVIDO QUE ENTENDE GENTE (dono 10/12 20:00: "dois ouvidos de uma pessoa normal, gostei"; 11/12: "o motivo de
serem dois ouvidos é que assim um não disputa com o outro… um gera a voz, o outro entende o contexto, se complementam"; "as ferramentas
da stella são ferramentas do robô"; "Só faça o segundo ouvido"). O desenho: work/esbocos/voz-qualidade/ESBOCO.md, "MELHORIA DO OUVIDO
REAL (10–11/12)"; as matérias e o que já foi medido: work/esbocos/voz-qualidade/fichas/.
A ESTRUTURA (dono 11/12): "As ferramentas podem ser reutilizadas, assim 1 ensinamento já vale para os dois ouvidos, por 'ouvido' eu me
refiro ao que ele faz. Um ouvido ele escuta para saber como é uma linguagem de português e espanhol neutro sem sotaque — para gerar as
vozes. O outro ouvido é para escutar a voz da pessoa, para entender o sentimento dela, as palavras, a entonação (se estou fazendo uma
pergunta). Ou seja as ferramentas praticamente todas podem ser reutilizadas mas para funções diferentes." → este arquivo NÃO tem peça
própria: é a FUNÇÃO "entender gente", feita com as peças de regua/ (as mesmas que a função "gerar as vozes" usa para julgar). Uma fila de
ouvidos pequenos, cada um responde UMA coisa, e sai um resultado só: "o que esta pessoa disse, em que língua, e quem ela chamou?". Quando não tem certeza, a resposta certa é
"dúvida" — nunca o chute. O que ainda não aprendeu sai escrito "ainda não aprendeu" (não se inventa).
  1. A LÍNGUA e AS PALAVRAS — a peça de palavras de regua/sons.py (uma cópia só), aqui SEM ninguém dizer a língua, na placa.
     Medido: 120/120 em vozes de estúdio (10/12) · 27/27 nas falas do Argus · 600 pessoas reais: pt 99,7%, es 97,3% (11/12); com a
     dúvida (folga < 1 entre as duas línguas) acerta 99,5% do que responde e fica em dúvida em 2,8% das frases.
  2. QUEM FOI CHAMADO — chamado × citação (dono 11/12: "eu chamo um robô e fico falando com ele, se eu chamar outro robô, aí ele
     troca… se eu chamar vários robôs ao mesmo tempo, eles me escutam… similar ao 'acordar' de vocês"; "o Argus saber quando realmente
     estou chamando ele? E quando estou citando o nome dele mas falando com outra pessoa?"). NÃO é regra nova: usa a REGRA ÚNICA que já
     existe (central/quem.py chamados — a mesma das sessões e do Argus); o fio da conversa fica com quem conversa (quem.para_quem). Por
     enquanto só pela FORMA DA FRASE; a voz e o tom entram quando a escola os ensinar (matérias B e C). O nome dito sozinho só acorda.
  3. QUEM FALA · 4. O SENTIMENTO · 5. O SOTAQUE — ainda não aprendeu (matérias C, B e A da escola).
NUNCA GUARDA O ÁUDIO (dono 07/12: "sem gravações"): depois de ouvido, o arquivo é apagado.
Pedido: {"setor": "voz", "id": "...", "ouve": {"audio": "x.wav"}}   (o áudio na pasta do pedido)
Sai: resultado.json {estado: "OUVIDO", ouviu: {texto, lingua, lingua_certeza, folga, chamados, so_chamou, quem, sentimento, sotaque, segundos}}."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache   # o modelo na RAM (motor quente)
LINGUAS = {'pt': 'portuguese', 'es': 'spanish'}
DUVIDA_LINGUA = 1.0   # a folga entre as duas línguas abaixo da qual a resposta é "dúvida" (medido 11/12, estudo-ouvido-livro-1)
NAO_APRENDEU = 'ainda não aprendeu'


def lingua_e_palavras(wav):
    """→ {texto, lingua, folga, lingua_certeza}: a língua sai do que SOOU, sem ninguém dizer; depois as palavras, nessa língua.
    A peça é a do primeiro ouvido (regua/sons.py) — UMA cópia só na memória; aqui ela vai à placa enquanto ouve (uma conversa não espera
    os 6 s da CPU) e volta para a RAM em seguida."""
    import torch, librosa, lugares, sons
    y, _ = librosa.load(wav, sr=16000); p = sons.ouvidos()["asr"]
    with cache.modelo('whisper-da-regua', lambda: p.model) as m:
        dev = next(m.parameters()).device
        f = p.feature_extractor(y, sampling_rate=16000, return_tensors='pt').input_features.to(dev)
        lingua, folga = sons.lingua_das_feicoes(m, f)
        with torch.no_grad(): ids = m.generate(f, language=LINGUAS[lingua], task='transcribe', max_new_tokens=96)
    return {'texto': p.tokenizer.batch_decode(ids, skip_special_tokens=True)[0].strip(), 'lingua': lingua, 'folga': round(folga, 1),
            'lingua_certeza': 'certa' if folga >= DUVIDA_LINGUA else 'dúvida'}


def chamou(texto):
    """quem a pessoa CHAMOU nesta frase — pela REGRA ÚNICA que já existe (central/quem.py, aprovada 07/12: o nome que abre ou fecha a
    frase é chamado; depois de "o/do/el/con…" é falar DELE, citação). O FIO da conversa (com quem ela segue falando sem dizer o nome)
    continua sendo de quem conversa (quem.para_quem, no vigia): o ouvido só entrega o que ouviu NESTA frase."""
    import lugares; sys.path.insert(0, lugares.casa.central()); import quem
    return {'chamados': sorted(quem.chamados(texto)), 'so_chamou': quem.so_chamou(texto)}


def ouve(wav):
    """a fila dos ouvidos pequenos → o que a pessoa disse, em que língua e quem ela chamou; o resto, honesto: ainda não aprendeu."""
    t = time.time(); o = lingua_e_palavras(wav); o.update(chamou(o['texto']))
    o.update({'quem': NAO_APRENDEU, 'sentimento': NAO_APRENDEU, 'sotaque': NAO_APRENDEU, 'segundos': round(time.time() - t, 2)})
    return o


def roda(pedido, saida, base='.'):
    d = pedido['ouve']; os.makedirs(saida, exist_ok=True); wav = os.path.join(base, d['audio'])
    res = {'setor': 'voz', 'ouve': {k: v for k, v in d.items() if k != 'audio'}, 'falas': [], 'selo': False}
    try: res['ouviu'] = ouve(wav); res['estado'] = 'OUVIDO'
    except Exception as e: res['estado'] = 'NÃO OUVIU'; res['motivo'] = '%s: %s' % (type(e).__name__, e)
    finally:
        try: os.remove(wav); res['audio'] = 'apagado'   # nunca guarda o áudio de uma pessoa
        except OSError: res['audio'] = 'não apagado'
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
