# VÍDEO DE VERDADE · O TRANSMISSOR (aprovado pelo dono 06/12 21:13; work/esbocos/mesa-video/ESBOCO.md). UM sistema só para todo
# aparelho que mora no PC — hoje, os olhos do Argus no escritório (a conferência e o aparelho dele; a mesa velha saiu em 14/12).
# O Chrome do aparelho FILMA a própria aba (CDP Page.startScreencast: os quadros já prontos) → uma aba "transmissora" no mesmo
# navegador desenha cada quadro num canvas → canvas.captureStream() → WebRTC → o celular do dono recebe num <video>.
# Quem COMEÇA é quem olha (o celular, com o escritório ou a câmera ampliada aberta): ele deixa a OFERTA em stellaVideoPede/<OLHO>; o
# Transmissor responde em stellaVideoResp/<OLHO> (SinalEscritorio). Sem ninguém olhando, a câmera do Chrome fica DESLIGADA (não pesa
# no PC nem nos outros robôs). O vídeo não passa pela nuvem — só a apresentação (a oferta e a resposta, uma vez).
import base64, glob, json, os, sys, threading, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import casa

STUN = [{'urls': 'stun:stun.l.google.com:19302'}]
QPS = 30             # quadros por segundo do vídeo (28/12: eram 15, e a câmera parecia travada ao lado do app, que anda a 60)
TAXA = 6_000_000     # bits por segundo no máximo (nítido para texto pequeno; subiu com os quadros: o dobro de quadros na mesma taxa borrava)
# O OLHO DAS SESSÕES (dono 06/12 23:07: "tela a cada 15 segundos é extremamente ineficiente… você precisa de um vídeo também"). As
# sessões moram na nuvem, onde o WebRTC não passa (sem UDP); mas elas leem a pasta do PC. Então o MESMO filme vai, quadro a quadro,
# para a pasta central/sala/olho/<quem>/ (cada quadro = uma mudança na tela, com a hora no nome) enquanto uma sessão olha — ela
# deixa o arquivo "quer" e o renova; sem renovar em 30 s, para. Só no disco do PC: nada passa pela nuvem.
OLHO_GUARDA = 400    # os últimos quadros (os mais velhos saem)
OLHO_VALE = 30       # segundos que um "quer" vale
JS = """
window.vsIni = (w, h, qps, stun) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h; document.body.appendChild(c);
  window._vs = { cx: c.getContext('2d'), w, h, stun, pcs: [], q: 0, stream: c.captureStream(qps) };
  window._vs.stream.getVideoTracks().forEach(t => { try { t.contentHint = 'detail'; } catch (e) {} });   // texto nítido > movimento liso
  window.vsQuadro = b64 => { const i = new Image(); i.onload = () => { _vs.ultima = i; _vs.cx.drawImage(i, 0, 0, w, h); _vs.q++; }; i.src = 'data:image/jpeg;base64,' + b64; };
  // A TELA PARADA FICA NÍTIDA (dono 07/12 00:40: "moles e com quadradinhos"): o Chrome só manda quadro quando a tela muda, e o vídeo
  // ficava no 1º quadro depois da mudança — o mais borrado. Redesenhar o último quadro sem parar deixa o codificador refinar a
  // imagem parada até ela ficar limpa (texto parado = imagem perfeita em ~1 s).
  setInterval(() => { if (_vs.ultima) _vs.cx.drawImage(_vs.ultima, 0, 0, w, h); }, Math.round(1000 / qps));
};
window.vsResponde = async (oferta, taxa, id) => {
  const pc = new RTCPeerConnection({ iceServers: _vs.stun }); pc._id = id; _vs.pcs.push(pc);
  const env = _vs.stream.getTracks().map(t => pc.addTrack(t, _vs.stream));
  pc.ondatachannel = e => { e.channel.onmessage = m => { (_vs.toques = _vs.toques || []).push(String(m.data).slice(0, 80)); }; };   // O TOQUE DE QUEM OLHA (29/12: a prova de "não sou um robô" é o dono quem toca, pela câmera): vem direto do celular, por dentro da mesma ligação do vídeo
  pc.onconnectionstatechange = () => { if (pc.connectionState === 'failed') _vs.caiu = (_vs.caiu || 0) + 1; if (['failed', 'closed'].includes(pc.connectionState)) { _vs.pcs = _vs.pcs.filter(x => x !== pc); try { pc.close(); } catch (e) {} } };
  await pc.setRemoteDescription(JSON.parse(oferta));
  _vs.ultimoCaminho = { pc: [], celular: vsCaminhos(JSON.parse(oferta)) };
  await pc.setLocalDescription(await pc.createAnswer());
  // o teto e o "nunca baixar a resolução" valem só DEPOIS da negociação (antes dela, o setParameters falhava calado e nada valia)
  env.forEach(s => { try { const p = s.getParameters(); (p.encodings && p.encodings.length ? p.encodings : (p.encodings = [{}])).forEach(e => { e.maxBitrate = taxa; e.scaleResolutionDownBy = 1; }); p.degradationPreference = 'maintain-resolution'; s.setParameters(p); } catch (e) {} });
  await new Promise(r => { setTimeout(r, 3000); if (pc.iceGatheringState === 'complete') r(); pc.onicegatheringstatechange = () => pc.iceGatheringState === 'complete' && r(); });
  _vs.ultimoCaminho.pc = vsCaminhos(pc.localDescription);   // fica guardado mesmo depois de a ligação cair e sair da lista
  return JSON.stringify(pc.localDescription);
};
window.vsToques = () => { const t = (window._vs && _vs.toques) || []; if (window._vs) _vs.toques = []; return t; };
window.vsLigados = () => (window._vs ? _vs.pcs.filter(p => p.connectionState === 'connected').length : 0);   // quem JÁ recebe o filme (olhando conta também quem ainda está ligando)
window.vsCaminhos = d => ((d && d.sdp) || '').split('\\n').filter(l => l.startsWith('a=candidate:')).map(l => { const f = l.trim().split(' '); return f[7] + ' ' + f[2] + ' ' + (f[4].endsWith('.local') ? 'nome.local' : f[4].includes(':') ? 'ipv6' : f[4].split('.').slice(0, 2).join('.') + '.x.x'); });   // por onde cada lado diz que dá para chegar: o tipo, o protocolo e o começo do endereço (o resto não vai ao registro)
window.vsEstado = () => (window._vs ? { caiu: _vs.caiu || 0, pcs: _vs.pcs.map(p => p.connectionState + '/' + p.iceConnectionState), pc: [...new Set(_vs.pcs.flatMap(p => vsCaminhos(p.localDescription)))], celular: [...new Set(_vs.pcs.flatMap(p => vsCaminhos(p.remoteDescription)))], ultimo: _vs.ultimoCaminho || null } : null);   // em que ponto cada ligação está (Transmissor.estado)
window.vsOlhando = () => (window._vs ? _vs.pcs.filter(p => ['new', 'connecting', 'connected'].includes(p.connectionState)).length : 0);
window.vsFechaId = id => { _vs.pcs.filter(p => p._id === id).forEach(p => { try { p.close(); } catch (e) {} }); _vs.pcs = _vs.pcs.filter(p => p._id !== id); };
window.vsFecha = () => { if (window._vs) { _vs.pcs.forEach(p => { try { p.close(); } catch (e) {} }); _vs.pcs = []; } };
"""


class SinalEscritorio:
    """A apresentação pelo ESCRITÓRIO do Argus, sem a mesa (dono 14/12 09:49: "não existe mais mesa aberta"): o crachá do Argus lê a oferta
    que o celular do dono deixou em stellaVideoPede/<OLHO> e responde em stellaVideoResp/<OLHO> (a oferta e a resposta, uma vez).
    A REDE NUNCA SEGURA A CONFERÊNCIA (mesa 14/12 10:18: a conferência ficou parada): a leitura e a resposta correm ao lado (uma linha de
    trabalho só); pedido() devolve o que já chegou. A rede falhou (o crachá não veio): a câmera desiste nesta conferência, fica a foto."""
    def __init__(self, quem): self.quem, self.ultimo, self.ocupado, self.desistiu, self.erro = quem, None, False, False, None   # erro = por que a apresentação falhou (Transmissor.estado o conta: a câmera que não liga não fica muda)
    def _ao_lado(self, f):
        if self.ocupado or self.desistiu: return
        self.ocupado = True
        def faz():
            try: f()
            except Exception as e: self.desistiu = True; self.erro = 'ler o pedido do celular: %s: %s' % (type(e).__name__, str(e)[:80])
            finally: self.ocupado = False
        threading.Thread(target=faz, daemon=True).start()
    def pedido(self):
        def le():
            sys.path.insert(0, casa.robo('argus', 'motor')); import aovivo
            f = aovivo.le('stellaVideoPede/' + self.quem)
            self.ultimo = {'id': f['id'], 'oferta': f['oferta']} if f and 'id' in f and 'oferta' in f else None
        self._ao_lado(le); return self.ultimo
    def responde(self, id_, resposta):
        def grava():
            sys.path.insert(0, casa.robo('argus', 'motor')); import aovivo
            try: aovivo.grava('stellaVideoResp/' + self.quem, {'id': id_, 'resposta': resposta, 'em': int(time.time() * 1000)})
            except Exception as e: self.erro = 'gravar a resposta do PC: %s: %s' % (type(e).__name__, str(e)[:80])
        threading.Thread(target=grava, daemon=True).start()   # a resposta sempre sai (não espera a leitura)


class Transmissor:
    """Para UM aparelho (a aba pg do app, no contexto ctx). volta() a cada ~1 s: responde pedido novo; liga/desliga a filmagem.
    pg None = ainda sem tela: segue(pg) aponta a câmera para a aba que o olho acabou de abrir (a conferência abre uma aba por vez)."""
    def __init__(self, ctx, pg, sinal, w, h, dpr=2, log=print, olho=None, agora=time.time):
        self.pg, self.sinal, self.log, self.visto, self.filmando = pg, sinal, log, None, False
        self.olho, self.agora, self.gravando = olho, agora, False
        if olho: os.makedirs(olho, exist_ok=True)
        self.w, self.h, self.dpr, self.quadros = w, h, dpr, 0
        self.tx = ctx.new_page(); self.tx.evaluate(JS); self.tx.evaluate('([w,h,q,s])=>vsIni(w,h,q,s)', [w * dpr, h * dpr, QPS, STUN])
        self.cdp = None
        if pg is not None: self.segue(pg)

    def segue(self, pg):
        """a câmera passa a filmar esta aba (a anterior fechou ou foi trocada); filmando, continua filmando — o vídeo do celular segue o mesmo"""
        if self.cdp is not None:
            try: self.cdp.detach()
            except Exception: pass
        self.pg = pg; self.cdp = pg.context.new_cdp_session(pg); self.cdp.on('Page.screencastFrame', self._quadro)
        if self.filmando: self.filmando = False; self._filma(True)

    def _quadro(self, e):
        try:
            self.cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']})
            self.tx.evaluate('b=>vsQuadro(b)', e['data']); self.quadros += 1
        except Exception: pass
        if self.gravando: self._grava(e['data'])

    def _grava(self, b64):
        try:
            open(os.path.join(self.olho, '%d.jpg' % int(self.agora() * 1000)), 'wb').write(base64.b64decode(b64))
            q = sorted(glob.glob(os.path.join(self.olho, '[0-9]*.jpg')))
            for f in q[:-OLHO_GUARDA]: os.remove(f)
        except OSError: pass

    def sessao_olhando(self):
        try: return self.agora() - os.path.getmtime(os.path.join(self.olho, 'quer')) < OLHO_VALE
        except (OSError, TypeError): return False

    def _filma(self, sim):
        if sim == self.filmando or self.cdp is None: return
        if sim: self.cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 75, 'maxWidth': self.w * self.dpr, 'maxHeight': self.h * self.dpr, 'everyNthFrame': 1})
        else: self.cdp.send('Page.stopScreencast')
        self.filmando = sim; self.log('vídeo: %s' % ('alguém está olhando — filmando' if sim else 'ninguém olhando — câmera desligada'))

    def volta(self):
        p = self.sinal.pedido()
        if p and not p['oferta']:   # quem olhava saiu (o celular avisa: oferta vazia com o mesmo id) — fecha na hora, sem esperar a rede
            if p['id'] == self.visto: self.tx.evaluate('id=>vsFechaId(id)', p['id']); self.visto = p['id'] + ':fim'
        elif p and p['id'] != self.visto:
            self.visto = p['id']
            try: self.sinal.responde(p['id'], self.tx.evaluate('([o,t,i])=>vsResponde(o,t,i)', [p['oferta'], TAXA, p['id']]))
            except Exception as e: self.falhou = str(e)[:120]; self.log('vídeo: não deu para responder (%s)' % self.falhou)
        g = bool(self.olho) and self.sessao_olhando()
        if g != self.gravando: self.gravando = g; self.log('olho: %s' % ('uma sessão está olhando — gravando os quadros' if g else 'nenhuma sessão olhando'))
        self._filma(bool(self.tx.evaluate('()=>vsOlhando()')) or g)
        t = self.agora(); m = getattr(self, '_medida', None)   # A MEDIDA (28/12: o dono viu a câmera aos trancos, e o registro não dizia quantos quadros o PC filmava): a cada 10 s filmando, quantos chegaram do Chrome e quantos a aba transmissora desenhou
        if not self.filmando: self._medida = None
        elif m is None: self._medida = (t, self.quadros, self.tx.evaluate('()=>_vs.q'))
        elif t - m[0] >= 10:
            d = self.tx.evaluate('()=>_vs.q'); self.log('vídeo: em %.0f s o Chrome filmou %d quadros (%.1f por segundo) e a transmissora desenhou %d' % (t - m[0], self.quadros - m[1], (self.quadros - m[1]) / (t - m[0]), d - m[2])); self._medida = (t, self.quadros, d)

    def estado(self):
        """em que ponto a ligação com quem olha ficou, em palavras — para quem chamou contar (31/12: a câmera da pesquisa ficou em "ligando…" no balão do dono, e o registro não dizia por quê)"""
        if getattr(self.sinal, 'erro', None): return 'a apresentação falhou (%s)' % self.sinal.erro
        if getattr(self, 'falhou', None): return 'o PC não conseguiu responder ao celular (%s)' % self.falhou
        if self.visto is None: return 'o pedido do celular não chegou ao PC'
        try: e = self.tx.evaluate('()=>vsEstado()') or {}
        except Exception as x: return 'a aba transmissora não respondeu (%s)' % type(x).__name__
        P = e.get('pcs') or []
        if any(p.startswith('connected') for p in P): return 'ligada'
        u = e.get('ultimo') or {}   # POR ONDE CADA LADO DISSE QUE DÁ PARA CHEGAR (31/12: a ligação ficava em "checking" e o registro não dizia que caminhos os dois tinham oferecido)
        return 'o PC respondeu ao celular, mas a ligação do vídeo não fechou (%s; caiu %d) · os caminhos do PC: %s · os do celular: %s' % (', '.join(P) or 'nenhuma aberta', e.get('caiu') or 0, '; '.join(e.get('pc') or u.get('pc') or ()) or 'nenhum', '; '.join(e.get('celular') or u.get('celular') or ()) or 'nenhum')

    def ligado(self):
        """alguém já está RECEBENDO o filme? (filmando = alguém pediu; a ligação leva uns segundos)"""
        try: return bool(self.tx.evaluate('()=>vsLigados()'))
        except Exception: return False

    def toques(self):
        """os toques que quem olha deu na câmera desde a última vez → [(x, y)], de 0 a 1 dentro da tela filmada"""
        out = []
        try:
            for t in self.tx.evaluate('()=>vsToques()'):
                o = json.loads(t); x, y = float(o['x']), float(o['y'])
                if 0 <= x <= 1 and 0 <= y <= 1: out.append((x, y))
        except Exception: pass
        return out

    def fecha(self):
        try: self._filma(False); self.tx.evaluate('()=>vsFecha()'); self.tx.close()
        except Exception: pass
