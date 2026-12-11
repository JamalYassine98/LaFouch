"""O SEGUNDO OUVIDO DA STELLA — O QUE ENTENDE GENTE (dono 10/12 20:00: "dois ouvidos de uma pessoa normal, gostei"; 11/12: "o motivo de
serem dois ouvidos é que assim um não disputa com o outro… um gera a voz, o outro entende o contexto, se complementam"; "as ferramentas
da stella são ferramentas do robô"; "Só faça o segundo ouvido"). O desenho: work/esbocos/voz-qualidade/ESBOCO.md, "MELHORIA DO OUVIDO
REAL (10–11/12)"; as matérias e o que já foi medido: work/esbocos/voz-qualidade/fichas/.
O MOLDE É O DO PRIMEIRO (regua/): uma fila de OUVIDOS PEQUENOS, cada um responde UMA coisa, e sai um resultado só. O primeiro julga "esta
voz gerada está boa?"; este responde "o que esta pessoa disse, em que língua, e para quem?". Quando não tem certeza, a resposta certa é
"dúvida" — nunca o chute. O que ainda não aprendeu sai escrito "ainda não aprendeu" (não se inventa).
  1. A LÍNGUA e AS PALAVRAS — a mesma peça do primeiro (o Whisper small de regua/sons.py), aqui SEM ninguém dizer a língua, na placa.
     Medido: 120/120 em vozes de estúdio (10/12) · 27/27 nas falas do Argus · 600 pessoas reais: pt 99,7%, es 97,3% (11/12); com a
     dúvida (folga < 1 entre as duas línguas) acerta 99,5% do que responde e fica em dúvida em 2,8% das frases.
  2. PARA QUEM — chamado × citação × continuação (dono 11/12: "eu chamo um robô e fico falando com ele, se eu chamar outro robô, aí ele
     troca… se eu chamar vários robôs ao mesmo tempo, eles me escutam… similar ao 'acordar' de vocês"; "o Argus saber quando realmente
     estou chamando ele? E quando estou citando o nome dele mas falando com outra pessoa?"). Por enquanto só pela FORMA DA FRASE e pelo FIO
     DA CONVERSA (quem já está acordado); a voz e o tom entram quando a escola os ensinar (matérias B e C). O nome dito sozinho acorda.
  3. QUEM FALA · 4. O SENTIMENTO · 5. O SOTAQUE — ainda não aprendeu (matérias C, B e A da escola).
NUNCA GUARDA O ÁUDIO (dono 07/12: "sem gravações"): depois de ouvido, o arquivo é apagado.
Pedido: {"setor": "voz", "id": "...", "ouve": {"audio": "x.wav", "robos": ["argus", …], "acordados": ["argus"]}}   (o áudio na pasta do pedido)
Sai: resultado.json {estado: "OUVIDO", ouviu: {texto, lingua, lingua_certeza, folga, para, tipo, quem, sentimento, sotaque, segundos}}."""
import os, re, sys, json, time, unicodedata
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache   # o modelo na RAM (motor quente)
LINGUAS = {'pt': 'portuguese', 'es': 'spanish'}
DUVIDA_LINGUA = 1.0   # a folga entre as duas línguas abaixo da qual a resposta é "dúvida" (medido 11/12, estudo-ouvido-livro-1)
NAO_APRENDEU = 'ainda não aprendeu'
APELIDOS = {'luna': 'lulinet', 'lana': 'laulinet'}   # dono 09/12: Lulinet, "carinhosamente conhecida como Luna"; Laulinet, a Lana
_P = {}


def _modelo():
    from transformers import WhisperProcessor, WhisperForConditionalGeneration
    _P['proc'] = WhisperProcessor.from_pretrained('openai/whisper-small')
    return WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval()


def lingua_e_palavras(wav):
    """→ {texto, lingua, folga, lingua_certeza}: a língua sai do que SOOU, sem ninguém dizer; depois as palavras, nessa língua."""
    import torch, librosa
    y, _ = librosa.load(wav, sr=16000)
    with cache.modelo('whisper-ouvido', _modelo) as m:
        proc = _P['proc']; tok = proc.tokenizer; dev = next(m.parameters()).device
        f = proc(y, sampling_rate=16000, return_tensors='pt').input_features.to(dev)
        with torch.no_grad():
            lg = m(f, decoder_input_ids=torch.tensor([[m.config.decoder_start_token_id]], device=dev)).logits[0, -1].float()
            nota = {l: lg[tok.convert_tokens_to_ids('<|%s|>' % l)].item() for l in LINGUAS}
            lingua = max(nota, key=nota.get); folga = abs(nota['pt'] - nota['es'])
            ids = m.generate(f, language=LINGUAS[lingua], task='transcribe', max_new_tokens=96)
    return {'texto': proc.batch_decode(ids, skip_special_tokens=True)[0].strip(), 'lingua': lingua, 'folga': round(folga, 1),
            'lingua_certeza': 'certa' if folga >= DUVIDA_LINGUA else 'dúvida'}


def _cru(t): return ''.join(c for c in unicodedata.normalize('NFD', (t or '').lower()) if unicodedata.category(c) != 'Mn')
_DELE = r'(?:o|a|os|as|el|la|do|da|del|de|ao|al|no|na|pro|pra|para|com|con|que|e|y|sobre)'   # antes do nome = fala-se DELE, não com ele


def para_quem(texto, robos=(), acordados=()):
    """pela FORMA DA FRASE e pelo FIO DA CONVERSA → {'tipo', 'para'}:
       acorda (só o nome: acorda e não é mensagem) · chamado (o nome no começo ou no fim da frase, como quem chama) · citação (o nome no meio,
       depois de "o/do/el/con…": fala-se dele) · continuação (sem nome, e já há robô acordado: segue com ele) · ninguém · dúvida."""
    t = _cru(texto); P = re.findall(r'[a-z0-9]+', t); nome = lambda w: APELIDOS.get(w, w)
    R = [r.lower() for r in robos]; A = [a.lower() for a in acordados]
    onde = [(i, nome(w)) for i, w in enumerate(P) if nome(w) in R]
    if not P: return {'tipo': 'ninguém', 'para': []}
    if not onde: return {'tipo': 'continuação', 'para': A} if A else {'tipo': 'ninguém', 'para': []}
    nomes = list(dict.fromkeys(n for _, n in onde))
    if all(nome(w) in R or w in ('e', 'y', 'oi', 'ola', 'hola', 'ei', 'ey') for w in P): return {'tipo': 'acorda', 'para': nomes}
    chamados, citados = [], []
    for i, n in onde:
        antes = P[i - 1] if i else ''
        comeco = all(nome(w) in R or w in ('e', 'y', 'oi', 'ola', 'hola', 'ei', 'ey', 'bom', 'boa', 'buen', 'buenos', 'buenas', 'dia', 'dias', 'tarde', 'tardes', 'noite', 'noches') for w in P[:i])
        fim = all(nome(w) in R or w in ('e', 'y') for w in P[i + 1:]) and bool(re.search(r',\s*[^,]*$', t))   # "…, Argus" no fim, depois de vírgula
        if re.fullmatch(_DELE, antes) and not comeco: citados.append(n)
        elif comeco or fim: chamados.append(n)
    chamados = list(dict.fromkeys(chamados))
    if chamados: return {'tipo': 'chamado', 'para': chamados}
    if citados and len(citados) == len(onde): return {'tipo': 'citação', 'para': A}   # falou DELE: quem recebe é quem já estava acordado (ou ninguém)
    return {'tipo': 'dúvida', 'para': nomes}


def ouve(wav, robos=(), acordados=()):
    """a fila dos ouvidos pequenos → o que a pessoa disse, em que língua e para quem; o resto, honesto: ainda não aprendeu."""
    t = time.time(); o = lingua_e_palavras(wav); o.update(para_quem(o['texto'], robos, acordados))
    o.update({'quem': NAO_APRENDEU, 'sentimento': NAO_APRENDEU, 'sotaque': NAO_APRENDEU, 'segundos': round(time.time() - t, 2)})
    return o


def roda(pedido, saida, base='.'):
    d = pedido['ouve']; os.makedirs(saida, exist_ok=True); wav = os.path.join(base, d['audio'])
    res = {'setor': 'voz', 'ouve': {k: v for k, v in d.items() if k != 'audio'}, 'falas': [], 'selo': False}
    try: res['ouviu'] = ouve(wav, d.get('robos') or (), d.get('acordados') or ()); res['estado'] = 'OUVIDO'
    except Exception as e: res['estado'] = 'NÃO OUVIU'; res['motivo'] = '%s: %s' % (type(e).__name__, e)
    finally:
        try: os.remove(wav); res['audio'] = 'apagado'   # nunca guarda o áudio de uma pessoa
        except OSError: res['audio'] = 'não apagado'
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
