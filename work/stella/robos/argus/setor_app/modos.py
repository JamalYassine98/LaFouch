import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · setor App · os modos do app: os temas que o app tem (claro e escuro, ou só escuro) · SÓ a letra 1× (dono 01/12 21:01: "o meu celular não precisa aumentar a letra";
# as letras 1,1× e 1,2× são só do SITE) · com e sem biometria.
# A letra grande do Android, no APK, aumenta o TEXTO do WebView (textZoom). No simulador: motor/js/letra.js (abrir.abre(letra=…)),
# que aumenta os tamanhos do CSS antes de o app desenhar; a conferência de verdade da letra é no emulador Android.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'motor'))
from js import js
BIO = js('biometria', 'app'); ERRO_SALVAR = js('erro_salvar', 'app')   # setor_app/js/
LETRAS = [1.0]
# C (dono 02/12 15:56): os TEMAS são os que o APP deste commit tem — lidos do próprio app, num lugar só. Com o claro no CSS
# (data-tema="claro" ou prefers-color-scheme:light) = claro e escuro; sem o claro (o "só escuro", aprovado 02/12 12:02) = só escuro.
# Assim a mesma porta confere a v642 de hoje (dois temas) e a v642 + só escuro (um), sem ninguém trocar nada à mão.
_R = casa.raiz()
def temas_do_app(raiz=_R):
    try: css = open(os.path.join(raiz, 'www', 'style.css'), encoding='utf-8').read()
    except OSError: return ['claro', 'escuro']
    return ['claro', 'escuro'] if ('data-tema="claro"' in css or 'data-tema=claro' in css or 'prefers-color-scheme:light' in css) else ['escuro']
TEMAS = temas_do_app()
