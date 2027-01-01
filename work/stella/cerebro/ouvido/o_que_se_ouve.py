"""O QUE SE OUVE NUMA GRAVAÇÃO: as palavras e a língua (sons.escuta). É um pedido ao motor da voz {"ouve": ["som.wav"]}: os ouvidos já estão abertos nele. Sem som, ou só com barulho, não se ouve nada: o
ouvido de palavras, no silêncio, inventava uma frase."""
import os
import librosa
import sons, pedido_de_voz

CALADO = .006                    # o volume do trecho mais alto, abaixo do qual ninguém está falando


def pedido(p, saida, base): return {'falas': pedido_de_voz.uma_a_uma(p['ouve'], str, lambda a: _ouve(os.path.join(base, a)), 'não deu para ouvir', 200)}


def _ouve(som):
    y, _ = librosa.load(som, sr=16000); alto = float(librosa.feature.rms(y=y).max()) if len(y) else 0
    if alto < CALADO or not sons.tocados(y): return {'palavras': '', 'lingua': ''}
    lingua, palavras = sons.escuta(som); return {'palavras': palavras, 'lingua': lingua}
