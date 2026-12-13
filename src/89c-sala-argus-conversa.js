  // A MESA DA STELLA — o BALÃO de quem fala (aprovado 03/12 08:40–09:09; parte 2 das Conversas, dono 05/12 22:39): a resposta do robô
  // no chat único (src/nucleo/chat-unico.js) aparece em BALÃO no lugar dele — quem fala cresce e o aro acende (a cena), o balão nunca
  // cobre outro retrato (sobe até ficar livre). A conversa em si é a do chat único (saíram a do escritório e a da Mesa, 08/12).
  function msBalao(m, parado) {   // o balão em cima do retrato de quem falou; null = a vez do dono (sai o balão, ninguém cresce); parado = já nasceu (a tela redesenhou): volta sem animar
    var velho = document.getElementById('msBalao'), cena = typeof ML === 'object' && ML.cena;
    if (cena && cena.fala) cena.fala(m ? m.de : null);
    if (!m) { if (velho) velho.remove(); return true; }
    var rot = cena && cena.onde && cena.onde(m.de), caixa = document.getElementById('msLab');
    if (!rot || !caixa) { if (velho) velho.remove(); return false; }   // sem a cena (sem 3D): a resposta fica acima da caixa
    var b = velho && velho.dataset.k === m.de + '|' + m.texto ? velho : null;   // o mesmo balão: não anima de novo, só se ajeita
    if (!b) {
      if (velho) velho.remove();
      b = document.createElement('p'); b.id = 'msBalao'; b.className = 'msBalao'; b.dataset.k = m.de + '|' + m.texto;
      b.innerHTML = '<b>' + esc((RB_NOME[m.de] || '').replace(/^[OA] /, '')) + '</b><span></span>';
      caixa.querySelector('.msRots').appendChild(b);
      // as letras chegam como a fala (≈ 40 por segundo; reduzir movimento = de uma vez): o balão cresce junto, preso pela BASE (sobe)
      var sp = b.querySelector('span'), tx = m.texto, n = 0;
      if (parado) b.classList.add('parado');
      if (!REDUCED && !parado) (function letra() { if (!b.isConnected) return; n = Math.min(tx.length, n + 2); sp.textContent = tx.slice(0, n); msPoe(b, rot, caixa); if (n < tx.length) setTimeout(letra, 50); })();
      else sp.textContent = tx;
    }
    // a cena põe os nomes no lugar a cada quadro: o balão se ajeita no próximo quadro (e no seguinte, quando a cena acabou de nascer)
    var poe = function () { if (b.isConnected) msPoe(b, rot, caixa); };
    poe(); requestAnimationFrame(function () { poe(); requestAnimationFrame(poe); });
    return true;
  }
  function msPoe(b, rot, caixa) {
    var cx = caixa.getBoundingClientRect(), r = rot.getBoundingClientRect(), x = r.left + r.width / 2 - cx.left, y = r.top - cx.top - 72;   // em cima do retrato
    var bx0 = Math.max(8, Math.min(cx.width - b.offsetWidth - 8, x - b.offsetWidth / 2)), bx1 = bx0 + b.offsetWidth, top = y - b.offsetHeight, voltas = 0;
    // nunca cobre outro retrato: sobe até ficar livre (os retratos = o quadrado de 64 px em cima de cada nome)
    var outros = [].slice.call(caixa.querySelectorAll('.rot')).filter(function (e) { return e !== rot; }).map(function (e) { var q = e.getBoundingClientRect(); return { l: q.left + q.width / 2 - 32 - cx.left, r: q.left + q.width / 2 + 32 - cx.left, t: q.top - 64 - cx.top, b: q.top - cx.top }; });
    while (voltas++ < 20 && outros.some(function (o) { return bx0 < o.r && bx1 > o.l && top < o.b && top + b.offsetHeight > o.t; })) top -= 16;
    var base = Math.max(8, top) + b.offsetHeight;   // a BASE do balão: ele cresce para cima com as letras, sem pular
    b.style.left = bx0 + 'px'; b.style.top = 'auto'; b.style.bottom = (cx.height - base) + 'px';
    b.style.setProperty('--fio', Math.max(8, y + 8 - base) + 'px');   // o fio de luz vai até o retrato
    b.style.setProperty('--seta', Math.max(16, Math.min(b.offsetWidth - 16, x - bx0)) + 'px');
  }
