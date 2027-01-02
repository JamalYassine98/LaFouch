"""A SAÍDA: a fala que vai ao senhor, venha de quem vier.

    a fala pronta → a língua → ◇ mandou um arquivo? ele sobe à nuvem → os versículos da Elia viram cartões → o balão, no chat

É a página "A SAÍDA" do circuito. Quem chega aqui: quem pensou e falou, a memória, uma ferramenta ou um motor (caminho_da_mensagem), a cabeça
quando termina (conversas_em_espera), e a Stella, quando é ela quem chama (chama_o_dono)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, re, shutil, subprocess, time, urllib.error, urllib.parse
import conversa, cracha, pedido_do_app, personalidade, resposta_da_cabeca, valores, cadernos
from fonte.elia import a_fala
from voz import banco_da_voz

# O ARQUIVO QUE VAI NA CONVERSA: o tipo que o app mostra → as extensões que entram, a que sobe, o tipo do conteúdo e o tamanho máximo. Nunca um programa.
ENTREGA = {'imagem': (('.jpg', '.jpeg', '.png', '.webp'), 'jpg', 'image/jpeg', 1600 * 1024),
           'video': (('.mp4', '.webm', '.mov', '.mkv', '.gif'), 'mp4', 'video/mp4', 25 * 1024 * 1024),
           'doc': (('.pdf', '.docx', '.xlsx', '.csv', '.pptx', '.txt', '.md', '.html', '.zip'), None, None, 20 * 1024 * 1024)}
DOC_TIPO = {'pdf': 'application/pdf', 'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'csv': 'text/csv', 'pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'txt': 'text/plain; charset=utf-8', 'md': 'text/markdown; charset=utf-8',
            'html': 'text/html; charset=utf-8', 'zip': 'application/zip'}


# ── a fala pronta ─────────────────────────────────────────────────────────────────────────

def a_fala_pronta(F, pid):
    """A FALA ESTÁ PRONTA (F = a fala que o atendimento respondeu): o texto, quem respondeu, a língua, e o arquivo, se as mãos tiraram uma foto"""
    texto = F.disse or personalidade.sem_motor(F.q)
    lingua = F.r['lingua'] if F.r.get('lingua') in ('pt', 'es') and texto == F.r.get('texto') else banco_da_voz.lingua_da(texto)   # A LÍNGUA: quem escreveu a resposta a diz; a que não veio de um motor, ou mudou depois, é lida
    texto, anexo = arquivo(texto, pid, F.CX, F.log)
    return dict(de_quem(F.q, texto, lingua), degrau=F.r.get('degrau'), lingua=lingua, **({'arquivo': anexo} if anexo else {}))


def de_quem(quem, texto, lingua=None):
    """a fala de alguém, como vai ao app: de quem é (o balão é dele) e, se ele tem voz, as etiquetas das frases no banco da voz"""
    E = banco_da_voz.etiquetas(quem, texto, lingua) if quem in casa.CORPOS else None
    return {'de': quem, 'texto': texto, **({'falas': E} if E else {})}


def para_o_app(dele, outros=(), biblia_na_lingua=None, antes=()):
    """O BALÃO É DE QUEM RESPONDEU, e os outros que ele chamou vêm depois, cada um no seu (`mais`). OS VERSÍCULOS DA ELIA: cada um vira um
    cartão no balão dela, na língua que o dono escolheu para eles"""
    L = []
    for x in [*(antes or ()), dele, *(outros or ())]:
        cartoes = a_fala.baloes(x['texto'], biblia_na_lingua) if x.get('de') in casa.SO_DO_DONO else []
        L += [dict({'de': x['de']} if i else x, **c) for i, c in enumerate(cartoes)] or [x]
    return dict(L[0], mais=L[1:]) if L[1:] else L[0]


# ── o arquivo ───────────────────────────────────────────────────────────────────────────

def arquivo(fala, pid, CX, log=print):
    """◇ MANDOU UM ARQUIVO? A fala traz ARQUIVO{o caminho} → (a fala sem a marca, o que o app precisa para mostrar o arquivo — ou None).
    Não deu: a fala vai sem ele, dizendo que não deu."""
    m = re.search(r'ARQUIVO\s*\{\s*([^{}\n]{1,300}?)\s*\}', fala or '')
    if not m: return fala, None
    fala = (fala[:m.start()] + fala[m.end():]).strip()
    try: anexo = _sobe_a_nuvem(m.group(1).strip().strip('"\''), pid, CX)
    except Exception as e: log('o arquivo da conversa (segue sem ele): %s' % str(e)[:200]); return (fala + ' (Não consegui mandar o arquivo, senhor.)').strip(), None
    return fala or 'Aqui está, senhor.', anexo


def _sobe_a_nuvem(nome, pid, CX):
    """ELE SOBE À NUVEM → {cam: o endereço, tipo, nome, tam, seg}. Só entra o que está na pasta da sessão que o fez, ou a foto que um olho
    tirou; e a nuvem só deixa criar (não troca nem apaga): o que já subiu não sobe de novo"""
    import canal, ffmpeg
    da_sessao = resposta_da_cabeca.no_lugar(pid, nome); arq = da_sessao or os.path.realpath(nome)
    fim = os.path.splitext(arq)[1].lower(); tipo = next((k for k, v in ENTREGA.items() if fim in v[0]), None)
    foto_do_olho = tipo == 'imagem' and arq.startswith(os.path.realpath(canal.PASTA) + os.sep)
    if not (da_sessao or foto_do_olho) or not os.path.isfile(arq) or not tipo: raise ValueError('o arquivo não está na pasta da sessão (nem é foto de um olho) ou não é de um tipo que a conversa entrega')
    _, ext, conteudo, teto = ENTREGA[tipo]; ext = ext or fim[1:]; conteudo = conteudo or DOC_TIPO[ext]
    pasta = os.path.join(CX, 'fotos-chat'); os.makedirs(pasta, exist_ok=True)
    pronto = os.path.join(pasta, 'r-%s.%s' % (pid, ext)); ja_subiu = pronto + '.subiu'; ff = ffmpeg.ffmpeg()
    if not os.path.exists(ja_subiu): _converte(arq, pronto, tipo, teto, ff)
    if os.path.getsize(pronto) > teto: raise ValueError('o arquivo passa do tamanho que a conversa entrega (%d MB)' % (teto // (1024 * 1024)))
    cam = 'stellaFotos/r-%s.%s' % (pid, ext)
    if not os.path.exists(ja_subiu):
        cracha.chama('POST', 'https://firebasestorage.googleapis.com/v0/b/%s.firebasestorage.app/o?uploadType=media&name=%s' % (casa.ESCRITORIO, urllib.parse.quote(cam, safe='')),
                     robo='argus', cab={'Content-Type': conteudo}, cru=open(pronto, 'rb').read(), prazo=600)   # (um vídeo leva mais que o minuto das outras chamadas)
        open(ja_subiu, 'w').close()
    return {'cam': cam, 'tipo': tipo, 'nome': os.path.splitext(os.path.basename(arq))[0][:70] + '.' + ext, 'tam': os.path.getsize(pronto), 'seg': _duracao(pronto, ff) if tipo == 'video' else 0}


def _converte(arq, pronto, tipo, teto, ff):
    """a foto vira JPEG de até 1.600 px; o vídeo, MP4 que o celular toca, até 720 de altura; o documento vai como está. Passou do teto: menor"""
    roda = lambda *a: subprocess.run([ff, '-loglevel', 'error', '-y', '-i', arq, *a, pronto], check=True, timeout=600)
    foto = lambda lado, q: roda('-vf', "scale='min(%d,iw)':-2" % lado, '-q:v', str(q))
    video = lambda alto, crf: roda('-vf', "scale=-2:'min(%d,ih)'" % alto, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', str(crf), '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart')
    if tipo == 'doc': shutil.copyfile(arq, pronto); return
    faz, grande, menor = (foto, (1600, 4), (1100, 8)) if tipo == 'imagem' else (video, (720, 26), (480, 32))
    faz(*grande)
    if os.path.getsize(pronto) > teto: faz(*menor)


def _duracao(video, ff):
    """em segundos (o cartão a mostra): o próprio ffmpeg a diz ao ler o arquivo"""
    d = re.search(r'Duration: (\d+):(\d+):(\d+)', subprocess.run([ff, '-i', video], capture_output=True, text=True, timeout=60).stderr or '')
    return int(d.group(1)) * 3600 + int(d.group(2)) * 60 + int(d.group(3)) if d else 0


# ── quando é ela quem chama ─────────────────────────────────────────────────────────────────────

def chama_o_dono(quem, texto, id_, CX=None):
    """ELA CHAMA O DONO: uma fala sem ele ter perguntado. Vai à entrada da nuvem (stellaEntrada), que avisa o celular e de onde o app a põe na
    conversa; e fica no histórico de quem falou, para o que ele responder ter o fio. id_ = o nome dela na nuvem: a mesma não vai duas vezes.
    → a hora em que foi (a da nuvem, a mesma que o app mostra)"""
    w = {'update': {'name': '%s/stellaEntrada/%s' % (pedido_do_app.FS.split('/v1/', 1)[1], id_),
                    'fields': {**valores.campos({'robo': pedido_do_app.ROBO, 'tipo': 'normal', 'assunto': quem, 'texto': texto[:500], 'de_onde': 'pc'}),
                               'expira': {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() + 90 * 86400))}}},
         'currentDocument': {'exists': False}, 'updateTransforms': [{'fieldPath': 'quando', 'setToServerValue': 'REQUEST_TIME'}]}
    try: em = pedido_do_app.escreve(w)['writeResults'][0]['transformResults'][0]['timestampValue']
    except urllib.error.HTTPError as e:
        if e.code != 409: raise
        return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())   # já tinha ido (o PC caiu antes de anotar)
    cadernos.na_caixa(CX); conversa.lembra(quem, 'sala', em, None, texto)
    return em
