# ARGUS · A CÂMERA DELE NA REUNIÃO (Mesa parte 3, parte 3; contrato: work/esbocos/mesa-compartilhada/CAMERA.md). Depois de cada passo
# das mãos, a foto da tela (JPEG ≤ 200 KB) + o ponteiro (onde tocou, % da tela) + a tela e o que faz vão para a sala pelo PRÓPRIO app
# do aparelho dele (window.__lfMesa.aqui — o login é o crachá da sala; a câmera não guarda chave nenhuma). No máximo 1 por segundo
# e só com a mesa aberta: o app recusa fora dela. Um documento só por sessão, sobrescrito: nada se acumula na nuvem.
import base64, time

LIMITE = 200 * 1024


class Camera:
    def __init__(self, maos, intervalo=1.0):
        self.m, self.intervalo, self.ultima, self.enviadas, self.erros, self.ultimo_erro = maos, intervalo, 0.0, 0, [], ''

    def _jpg(self):
        for q in (72, 60, 48, 36, 26):   # a foto em 2× cabe no limite da regra (diminui a qualidade, nunca corta nem encolhe a tela)
            b = self.m.pg.screenshot(type='jpeg', quality=q, scale='device')
            if len(b) <= LIMITE: return b
        return None

    def mostra(self, faz=None, forca=False):
        """manda o quadro de agora; devolve True se mandou. Sem pressa: dentro do intervalo, espera o próximo passo."""
        if not forca and time.monotonic() - self.ultima < self.intervalo: return False
        self.m._casa()
        b = self._jpg()
        o = {'faz': (faz or (self.m.passos[-1][0] if self.m.passos else 'na mesa'))[:80], 'x': self.m.ponto['x'], 'y': self.m.ponto['y'],
             'jpg': base64.b64encode(b).decode() if b else ''}
        r = self.m.pg.evaluate("o=>window.__lfMesa&&window.__lfMesa.aqui?window.__lfMesa.aqui(o).then(()=>'ok',e=>'erro: '+e.message):'sem a porta'", o)
        self.ultima = time.monotonic()
        if r != 'ok': self.erros.append(r); return False
        self.enviadas += 1; self.ultimo_erro = ''; return True
