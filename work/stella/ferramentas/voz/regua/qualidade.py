"""AS QUALIDADES DA VOZ (dono 06/12 10:09: "quero minha régua inteligente o suficiente para nunca mais gerar vozes robóticas para os
meus robôs"; esboço work/esbocos/voz-qualidade). O dono não sabe dizer QUAIS qualidades: a lista sai das medidas e do ouvido dele.
Aqui ficam as que a régua ainda não tinha, medidas por FRASE, em cima do alinhamento que medidas.py já faz (o começo e o fim de cada
palavra) — nada é medido duas vezes:
  entonação   tom_faixa_st (quanto o tom sobe e desce: p90 − p10 da frase, em semitons) · tom_desvio_st · tom_passo_st (o quanto o tom
              muda de uma palavra para a próxima)
  final       final_st (o tom dos últimos 150 ms de voz × os 350 ms antes: positivo = sobe, negativo = pousa) · final_ok (pergunta sobe, afirmação pousa)
  ênfase      relevo (a palavra mais forte sobre a mediana — volume, tom e duração por som, em desvios) · palavra_forte
  respiração  pausas_n, pausa_ms (mediana), pausa_parte (parte da frase que é pausa) · pausa_na_pontuacao (as pausas caem onde o texto
              tem vírgula ou ponto) · pausa_sem_pontuacao_n (pausa no meio da frase, onde o texto não pede)
  ritmo       silabas_por_s (sílabas de vogal por segundo de fala) · npvi (de medidas.py) — a VARIAÇÃO entre frases sai nas faixas
  som limpo   fundo_db (o que há nas pausas, sobre o pico) · estalos_por_s (saltos bruscos de amostra, como cliques)
  natural     nota UTMOS da frase e do pior pedaço (natural.py)
Uso: faixas(lista_de_medidas) → {número: {p10, p50, p90}} por língua (regua/espelho_qualidade_<lingua>.json — só números)."""
import re
import numpy as np

PAUSA_MIN_MS = 120   # silêncio dentro da frase que conta como respiro (abaixo disso é a própria articulação)


def _pontuacao(texto):
    """para cada palavra do texto (na ordem do alinhamento), se depois dela vem vírgula, ponto, interrogação…"""
    toks = re.findall(r"[\w'’-]+|[.,;:?!…]", texto)
    marca = []
    for t in toks:
        if re.match(r'[.,;:?!…]', t):
            if marca: marca[-1] = True
        else: marca.append(False)
    return marca


def mede(arq, texto, med):
    """med = o resultado de medidas.mede(arq, texto, lingua) (as palavras com ini/fim). Volta só números."""
    import parselmouth as pm
    snd = pm.Sound(arq); sr = int(snd.sampling_frequency); y = snd.values[0].astype(np.float64)
    # o tom em DUAS passadas (De Looze & Hirst): a 1ª acha a faixa da própria voz; a 2ª mede só dentro dela — sem os pulos de oitava
    F0 = snd.to_pitch(time_step=0.01, pitch_floor=60, pitch_ceiling=500).selected_array['frequency']; F0 = F0[F0 > 0]
    piso, teto = (float(np.percentile(F0, 15)) * 0.83, float(np.percentile(F0, 65)) * 1.92) if len(F0) > 10 else (60.0, 400.0)
    p = snd.to_pitch(time_step=0.01, pitch_floor=max(40.0, piso), pitch_ceiling=teto); F = p.selected_array['frequency']; T = p.xs()
    it = snd.to_intensity(time_step=0.01, minimum_pitch=60); I = np.array([it.get_value(t) or np.nan for t in T])
    vz = F > 0; ref = float(np.median(F[vz])) if vz.any() else 100.0
    st = np.where(vz, 12 * np.log2(np.where(vz, F, ref) / ref), np.nan)
    r = {}
    if vz.sum() > 10:
        r['tom_faixa_st'] = round(float(np.nanpercentile(st, 90) - np.nanpercentile(st, 10)), 2)
        r['tom_desvio_st'] = round(float(np.nanstd(st)), 2)
        tv = T[vz]; ult = tv[-1]; fim = vz & (T >= ult - 0.15); antes = vz & (T < ult - 0.15) & (T >= ult - 0.5)
        if fim.sum() >= 3 and antes.sum() >= 3:
            r['final_st'] = round(float(np.median(st[fim]) - np.median(st[antes])), 2)   # o fim da voz (150 ms) × o trecho antes dele
            pergunta = texto.strip().endswith('?')
            r['final_ok'] = bool(r['final_st'] > 0.5) if pergunta else bool(r['final_st'] < 0)
    pal = med.get('palavras') or []
    def janela(a, b): return (T >= a) & (T <= b)
    if len(pal) >= 3:
        tons, vols, durs = [], [], []
        for w in pal:
            j = janela(w['ini'], w['fim'])
            tons.append(float(np.nanmax(st[j])) if (j & vz).any() else np.nan)
            vols.append(float(np.nanmax(I[j])) if j.any() and not np.all(np.isnan(I[j])) else np.nan)
            durs.append((w['fim'] - w['ini']) / max(1, len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w['palavra'].lower()))))   # por sílaba
        z = lambda a: (np.array(a) - np.nanmean(a)) / (np.nanstd(a) + 1e-9)
        prom = np.nan_to_num(z(tons)) + np.nan_to_num(z(vols)) + np.nan_to_num(z(durs))
        cand = [i for i, w in enumerate(pal) if len(re.sub(r'\W', '', w['palavra'])) > 1] or list(range(len(pal)))   # 'e', 'a', 'o' não levam a frase
        k = max(cand, key=lambda i: prom[i]); r['relevo'] = round(float(prom[k] - np.median(prom)), 2); r['palavra_forte'] = pal[k]['palavra']
        passos = np.diff([x for x in tons if not np.isnan(x)])
        if len(passos): r['tom_passo_st'] = round(float(np.mean(np.abs(passos))), 2)
        # respiração: os vãos entre palavras vizinhas, onde o volume cai (pausa de verdade)
        marca = _pontuacao(texto); pausas, na, fora = [], 0, 0
        for i in range(len(pal) - 1):
            a, b = pal[i]['fim'], pal[i + 1]['ini']
            j = janela(a, b); q = I[j]
            mudo = int(np.sum(q < np.nanmax(I) - 30)) * 10 if j.any() else 0
            if mudo >= PAUSA_MIN_MS:
                pausas.append(mudo)
                if i < len(marca) and marca[i]: na += 1
                else: fora += 1
        dur = pal[-1]['fim'] - pal[0]['ini']
        r['pausas_n'] = len(pausas); r['pausa_ms'] = round(float(np.median(pausas))) if pausas else 0
        r['pausa_parte'] = round(sum(pausas) / 1000 / dur, 3) if dur > 0 else 0
        pede = sum(marca[:len(pal) - 1])
        r['pausa_na_pontuacao'] = round(na / pede, 2) if pede else None
        r['pausa_sem_pontuacao_n'] = fora
        vog = sum(1 for w in pal for _ in re.findall(r'[aeiouáéíóúâêôãõàü]+', w['palavra'].lower()))
        fala_s = dur - sum(pausas) / 1000
        if fala_s > 0: r['silabas_por_s'] = round(vog / fala_s, 2)
    # som limpo: o fundo nas pausas e os estalos (salto de amostra muito acima do normal da própria fala)
    d = np.abs(np.diff(y)); lim = np.percentile(d, 99.9) * 4
    r['estalos_por_s'] = round(float(np.sum(d > max(lim, 0.2))) / (len(y) / sr), 2)
    f = med.get('fala') or {}
    for k in ('npvi', 'pausa_fundo_db', 'variancia_global', 'declinacao_st_s', 'tom_mediano_hz'):
        if f.get(k) is not None: r[k] = f[k]
    if 'pausa_fundo_db' in r: r['fundo_db'] = r.pop('pausa_fundo_db')
    # as médias das palavras que medidas.py já dá (vibração, tubo, sopro)
    for k in ('jitter', 'shimmer', 'hnr', 'h1h2', 'inclinacao', 'agudos_lisura', 'troca_max', 'micro_melodia', 's_centro_hz', 'sopro_tom'):
        v = [w[k] for w in pal if isinstance(w.get(k), (int, float))]
        if v: r[k] = round(float(np.median(v)), 3)
    return r


def faixas(lista):
    """as faixas 10% · 50% · 90% de cada número, numa lista de medidas (uma língua). Também a VARIAÇÃO do ritmo entre frases."""
    out = {}
    nums = sorted({k for m in lista for k, v in m.items() if isinstance(v, (int, float)) and not isinstance(v, bool)})
    for k in nums:
        v = [m[k] for m in lista if isinstance(m.get(k), (int, float)) and not isinstance(m.get(k), bool)]
        if len(v) >= 3: out[k] = {'p10': round(float(np.percentile(v, 10)), 3), 'p50': round(float(np.percentile(v, 50)), 3), 'p90': round(float(np.percentile(v, 90)), 3), 'n': len(v)}
    ok = [m['final_ok'] for m in lista if 'final_ok' in m]
    if ok: out['final_ok_parte'] = round(sum(ok) / len(ok), 2)
    sp = [m['silabas_por_s'] for m in lista if m.get('silabas_por_s')]
    if len(sp) >= 3: out['velocidade_variacao'] = round(float(np.std(sp) / np.mean(sp)), 3)   # o ritmo que varia de uma frase para a outra
    return out
