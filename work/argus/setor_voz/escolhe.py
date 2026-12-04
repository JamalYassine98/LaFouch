"""A RÉGUA ESCOLHE, NÃO CORRIGE (dono 03/12 21:26–21:33: o es-8 ficou robótico porque cada som foi esticado e o tom redesenhado em cima
de uma voz pronta). A voz fala do jeito natural dela; só se mexe no que ela aceita NA HORA DE FALAR (velocidade, pontuação, a vogal
longa no fim da pergunta). Várias versões → cada uma ganha a voz do Guardião (troca de timbre) e o acabamento (volume e pontas, que não
mexem nos sons) → a RÉGUA INTEIRA mede todas (porta.confere: palavras, sons, acento, ritmo e pergunta dos paraguaios, acabamento,
semelhança com a voz aprovada, naturalidade) → fica a que tem menos problemas (empate: a mais natural).
Pedido: {"setor": "voz", "id": "...", "escolhe": {"frase": "...", "lingua": "es", "voz": "guardiao", "velocidades": [0.85, 0.9, 0.95, 1.0],
          "ultima_longa": [false, true]}}"""
import os, json, time, shutil


def roda(pedido, saida, base='.'):
    import fonemas, troca, prosodia
    porta = fonemas.regua()
    d = pedido['escolhe']; os.makedirs(saida, exist_ok=True); t = time.time()
    frase, lingua, voz = d['frase'], d.get('lingua', 'es'), d.get('voz', 'guardiao')
    corr = fonemas.dicionario(lingua); pal = [p for p in fonemas.palavras(frase) if p not in '.,?!;:¿¡']
    esperado = ' '.join(fonemas.fonemas_ipa(p, corr, lingua) for p in pal)
    from chatterbox.vc import ChatterboxVC
    import torch, torchaudio as ta
    vc = ChatterboxVC.from_pretrained('cuda' if torch.cuda.is_available() else 'cpu')
    res = {'setor': 'voz', 'escolhe': d, 'versoes': [], 'falas': []}
    for v in d.get('velocidades', [0.9, 1.0]):
        for longa in d.get('ultima_longa', [True]):
            nome = 'v%03d-%s' % (round(v * 100), 'longa' if longa else 'curta'); pasta = os.path.join(saida, nome)
            g = fonemas.roda({'fonemas': {'frase': frase, 'lingua': lingua, 'velocidade': v, 'ultima_longa': longa, 'so_gerar': True}}, pasta)
            final = os.path.join(saida, nome + '.wav')
            w = vc.generate(g['b'], target_voice_path=porta.VOZES[voz]); ta.save(final, w.cpu(), vc.sr)
            prosodia.acabamento(final)
            r = porta.confere({'arquivo': final, 'texto': frase, 'esperado': esperado, 'lingua': lingua, 'voz': voz}, saida)
            r.update({'versao': nome, 'velocidade': v, 'ultima_longa': longa, 'mandou': g['mandou']}); res['versoes'].append(r)
    res['versoes'].sort(key=lambda r: (len(r['problemas']), -(r.get('natural') or 0)))
    melhor = res['versoes'][0]; shutil.copy(os.path.join(saida, melhor['versao'] + '.wav'), os.path.join(saida, 'ESCOLHIDA.wav'))
    res['escolhida'] = melhor['versao']
    res['falas'] = [{'arquivo': 'ESCOLHIDA.wav', 'ok': melhor['ok'], 'problemas': melhor['problemas']}]
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
