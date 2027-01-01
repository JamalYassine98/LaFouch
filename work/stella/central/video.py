"""O FILME DO NAVEGADOR DO PC, ao vivo, no celular do dono: a câmera da conferência (maos/confere_tela) e a da pesquisa (fonte/pesquisa).

    o celular abre a câmera e deixa um pedido na nuvem (stellaVideoPede/<câmera>) → o PC responde (stellaVideoResp/<câmera>), e os dois se ligam direto: o filme não passa pela nuvem
    → o Chrome filma a própria aba, quadro a quadro; uma aba ao lado os desenha e os transmite → quem olha também toca, pela mesma ligação

Só filma enquanto alguém olha: sem ninguém, não pesa no PC."""
import json, threading, time

STUN = [{'urls': 'stun:stun.l.google.com:19302'}]      # quem diz a cada lado o endereço dele na internet
QPS = 30                         # quadros por segundo
TAXA = 6_000_000                 # bits por segundo, no máximo: letra pequena nítida
MEDE_A_CADA = 10                 # segundos: quantos quadros saíram, no registro
JS = r"""
(() => {      // (fechado em si: o navegador executaria sozinho uma função deixada no fim)
window.vsIni = (w, h, qps, stun) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h; document.body.appendChild(c);
  window._vs = { cx: c.getContext('2d'), w, h, stun, pcs: [], q: 0, caiu: 0, toques: [], stream: c.captureStream(qps) };
  _vs.stream.getVideoTracks().forEach(t => { try { t.contentHint = 'detail'; } catch (e) {} });   // texto nítido vale mais que movimento liso
  window.vsQuadro = b64 => { const i = new Image(); i.onload = () => { _vs.ultima = i; _vs.cx.drawImage(i, 0, 0, w, h); _vs.q++; }; i.src = 'data:image/jpeg;base64,' + b64; };
  // a tela parada fica nítida: o Chrome só manda quadro quando algo muda, e redesenhar o último deixa a imagem se refinar
  setInterval(() => { if (_vs.ultima) _vs.cx.drawImage(_vs.ultima, 0, 0, w, h); }, Math.round(1000 / qps));
};
window.vsResponde = async (oferta, taxa, id) => {
  const pc = new RTCPeerConnection({ iceServers: _vs.stun }); pc._id = id; _vs.pcs.push(pc);
  const env = _vs.stream.getTracks().map(t => pc.addTrack(t, _vs.stream));
  pc.ondatachannel = e => { e.channel.onmessage = m => { _vs.toques.push(String(m.data).slice(0, 80)); }; };
  pc.onconnectionstatechange = () => { if (pc.connectionState === 'failed') _vs.caiu++; if (['failed', 'closed'].includes(pc.connectionState)) { _vs.pcs = _vs.pcs.filter(x => x !== pc); try { pc.close(); } catch (e) {} } };
  await pc.setRemoteDescription(JSON.parse(oferta));
  _vs.caminhos = { pc: [], celular: vsCaminhos(JSON.parse(oferta)) };
  await pc.setLocalDescription(await pc.createAnswer());
  // o teto, e "nunca baixar a resolução": só valem depois do acordo entre os dois
  env.forEach(s => { try { const p = s.getParameters(); (p.encodings && p.encodings.length ? p.encodings : (p.encodings = [{}])).forEach(e => { e.maxBitrate = taxa; e.scaleResolutionDownBy = 1; }); p.degradationPreference = 'maintain-resolution'; s.setParameters(p); } catch (e) {} });
  await new Promise(r => { setTimeout(r, 3000); if (pc.iceGatheringState === 'complete') r(); pc.onicegatheringstatechange = () => pc.iceGatheringState === 'complete' && r(); });
  _vs.caminhos.pc = vsCaminhos(pc.localDescription);
  return JSON.stringify(pc.localDescription);
};
window.vsToques = () => _vs.toques.splice(0);
// por onde cada lado diz que dá para chegar a ele: o tipo, o transporte e a rede, sem o endereço inteiro
window.vsCaminhos = d => [...new Set(((d && d.sdp) || '').split('\n').filter(l => l.startsWith('a=candidate:')).map(l => { const f = l.trim().split(' '); return f[7] + ' ' + f[2] + ' ' + (f[4].endsWith('.local') ? 'nome.local' : f[4].includes(':') ? 'ipv6' : f[4].split('.').slice(0, 2).join('.') + '.x.x'); }))];
window.vsEstado = () => ({ caiu: _vs.caiu, pcs: _vs.pcs.map(p => p.connectionState + '/' + p.iceConnectionState), caminhos: _vs.caminhos || { pc: [], celular: [] } });
window.vsLigados = () => _vs.pcs.filter(p => p.connectionState === 'connected').length;
window.vsOlhando = () => _vs.pcs.filter(p => ['new', 'connecting', 'connected'].includes(p.connectionState)).length;
window.vsFecha = id => { _vs.pcs.filter(p => !id || p._id === id).forEach(p => { try { p.close(); } catch (e) {} }); _vs.pcs = _vs.pcs.filter(p => id && p._id !== id); };
})()
"""


class SinalEscritorio:
    """O PEDIDO E A RESPOSTA, pela nuvem, uma vez cada um, com o crachá do Argus. A rede corre ao lado e nunca segura quem trabalha: pedido() devolve o que já chegou. Falhou? Fica sem
    câmera nesta vez, e erro diz por quê"""
    def __init__(self, camera): self.camera, self.chegou, self.ocupado, self.desistiu, self.erro = camera, None, False, False, None

    def pedido(self):
        if not (self.ocupado or self.desistiu): self.ocupado = True; threading.Thread(target=self._le, daemon=True).start()
        return self.chegou

    def _le(self):
        try: import aovivo; f = aovivo.le('stellaVideoPede/' + self.camera); self.chegou = {'id': f['id'], 'oferta': f['oferta']} if f and 'id' in f and 'oferta' in f else None
        except Exception as e: self.desistiu = True; self.erro = 'ler o pedido do celular: %s: %s' % (type(e).__name__, str(e)[:80])
        finally: self.ocupado = False

    def responde(self, id_, resposta): threading.Thread(target=self._grava, args=({'id': id_, 'resposta': resposta, 'em': int(time.time() * 1000)},), daemon=True).start()

    def _grava(self, o):
        try: import aovivo; aovivo.grava('stellaVideoResp/' + self.camera, o)
        except Exception as e: self.erro = 'gravar a resposta do PC: %s: %s' % (type(e).__name__, str(e)[:80])


class Transmissor:
    """o filme de UMA aba (pg), para a câmera do sinal. Quem usa chama volta() a cada segundo, mais ou menos"""
    def __init__(self, navegador, pg, sinal, w, h, dpr=2, log=print):
        self.sinal, self.log, self.visto, self.filmando, self.falhou = sinal, log, None, False, None; self.w, self.h, self.quadros, self.cdp, self.medida = w * dpr, h * dpr, 0, None, None
        self.tx = navegador.new_page(); self.tx.evaluate(JS); self.tx.evaluate('([w,h,q,s])=>vsIni(w,h,q,s)', [self.w, self.h, QPS, STUN]); self.segue(pg)

    def segue(self, pg):
        """a câmera passa a filmar esta aba; quem olha continua na mesma ligação"""
        try: self.cdp and self.cdp.detach()
        except Exception: pass
        self.pg, self.cdp = pg, pg.context.new_cdp_session(pg); self.cdp.on('Page.screencastFrame', self._quadro)
        if self.filmando: self.filmando = False; self._filma(True)

    def _quadro(self, e):
        try: self.cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']}); self.tx.evaluate('b=>vsQuadro(b)', e['data']); self.quadros += 1
        except Exception: pass

    def _filma(self, sim):
        if sim == self.filmando: return
        if sim: self.cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 75, 'maxWidth': self.w, 'maxHeight': self.h, 'everyNthFrame': 1})
        else: self.cdp.send('Page.stopScreencast')
        self.filmando = sim; self.log('vídeo: %s' % ('alguém está olhando — filmando' if sim else 'ninguém olhando — câmera desligada'))

    def volta(self):
        """responde a quem pediu o filme, fecha para quem saiu (o pedido volta vazio), e liga ou desliga a câmera"""
        p = self.sinal.pedido()
        if p and not p['oferta']:
            if p['id'] == self.visto: self.tx.evaluate('id=>vsFecha(id)', p['id']); self.visto = p['id'] + ':fim'
        elif p and p['id'] != self.visto:
            self.visto = p['id']
            try: self.sinal.responde(p['id'], self.tx.evaluate('([o,t,i])=>vsResponde(o,t,i)', [p['oferta'], TAXA, p['id']]))
            except Exception as e: self.falhou = str(e)[:120]; self.log('vídeo: não deu para responder (%s)' % self.falhou)
        self._filma(bool(self.tx.evaluate('()=>vsOlhando()'))); self._mede()

    def _mede(self):
        """enquanto filma, o registro conta quantos quadros o Chrome mandou e quantos a aba desenhou: a câmera que anda aos trancos não fica sem explicação"""
        t, desenhou = time.time(), (lambda: self.tx.evaluate('()=>_vs.q')); m = self.medida
        if not self.filmando: self.medida = None
        elif m is None: self.medida = (t, self.quadros, desenhou())
        elif t - m[0] >= MEDE_A_CADA:
            d = desenhou(); self.log('vídeo: em %.0f s o Chrome filmou %d quadros (%.1f por segundo) e a transmissora desenhou %d' % (t - m[0], self.quadros - m[1], (self.quadros - m[1]) / (t - m[0]), d - m[2])); self.medida = (t, self.quadros, d)

    def estado(self):
        """em que ponto está a ligação com quem olha, em palavras: a câmera que não abriu diz por quê"""
        if self.sinal.erro: return 'a apresentação falhou (%s)' % self.sinal.erro
        if self.falhou: return 'o PC não conseguiu responder ao celular (%s)' % self.falhou
        if self.visto is None: return 'o pedido do celular não chegou ao PC'
        try: e = self.tx.evaluate('()=>vsEstado()')
        except Exception as x: return 'a aba transmissora não respondeu (%s)' % type(x).__name__
        if any(p.startswith('connected') for p in e['pcs']): return 'ligada'
        return 'o PC respondeu ao celular, mas a ligação do vídeo não fechou (%s; caiu %d) · os caminhos do PC: %s · os do celular: %s' % (', '.join(e['pcs']) or 'nenhuma aberta', e['caiu'], *('; '.join(e['caminhos'][k]) or 'nenhum' for k in ('pc', 'celular')))

    def ligado(self):
        """alguém já recebe o filme?"""
        try: return bool(self.tx.evaluate('()=>vsLigados()'))
        except Exception: return False

    def toques(self):
        """onde quem olha tocou, desde a última vez → [(x, y)], de 0 a 1 dentro da tela filmada"""
        L = []
        try:
            for t in self.tx.evaluate('()=>vsToques()'):
                o = json.loads(t); x, y = float(o['x']), float(o['y'])
                if 0 <= x <= 1 and 0 <= y <= 1: L.append((x, y))
        except Exception: pass
        return L

    def fecha(self):
        try: self._filma(False); self.tx.evaluate('()=>vsFecha()'); self.tx.close()
        except Exception: pass
