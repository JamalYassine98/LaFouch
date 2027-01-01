"""O TOM: a fala soou afirmação, pergunta ou exclamação? Quem responde é o ouvido que a escola da voz treinou (escola/voz/a_entonacao). É o terceiro juiz do estúdio, e só fala com certeza."""
import os, pickle, sys
import lugares


def soou(arq, frase, lingua):
    """→ (como soou, o que a frase pede); ou None: a entonação ainda não passou da trava dela, a frase tem mais de um tipo, ou ela não tem certeza"""
    import numpy as np
    f = lugares.casa.pc_escola('materia', 'entonacao-%s.pkl' % lingua, materia='voz')
    if not os.path.exists(f): return None
    d = pickle.load(open(f, 'rb'))
    if not d['ativo']: return None
    sys.path.insert(0, lugares.casa.escola('voz', 'estudos')); import entonacao_escola, entonacao_lugar, estudo_ouvidos_base, librosa
    pede = entonacao_escola.tipo(frase)
    if pede is None: return None
    a = librosa.effects.trim(librosa.load(arq, sr=16000)[0], top_db=35)[0]; m = entonacao_lugar.melodia_lugar(frase, a, lingua=lingua)
    if m is None: return None
    p = d['ouvido'].predict_proba([np.concatenate([m, estudo_ouvidos_base.whisper(a, lingua)[0]])])[0]
    return (d['tipos'][int(d['ouvido'].classes_[p.argmax()])], pede) if p.max() >= d['corte'] else None
