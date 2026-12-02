# ARGUS · setor App · os modos do app: claro E escuro · SÓ a letra 1× (dono 01/12 21:01: "o meu celular não precisa aumentar a letra";
# as letras 1,1× e 1,2× são só do SITE) · com e sem biometria.
# A letra grande do Android, no APK, aumenta o TEXTO do WebView (textZoom). No simulador: motor/js/letra.js (abrir.abre(letra=…)),
# que aumenta os tamanhos do CSS antes de o app desenhar; a conferência de verdade da letra é no emulador Android.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'motor'))
from js import js
BIO = js('biometria', 'app'); ERRO_SALVAR = js('erro_salvar', 'app')   # setor_app/js/
LETRAS = [1.0]
TEMAS = ['claro', 'escuro']
