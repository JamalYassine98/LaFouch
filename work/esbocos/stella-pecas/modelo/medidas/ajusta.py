import sys,subprocess;sys.path.insert(0,__import__('os').path.dirname(__file__))
import cv2,numpy as np
from mede import mede
from dist import nossas
A=[float(v) for v in sys.argv[1:5]]
p=lambda v:"V.tro.mexe=null;V.tro.alvo.curva=0;V.tro.alvo.olha=%f;"%v
js=["document.querySelector('[data-l=folha]').click();tela('cima');"+p(A[0])+"anda(75);0",p(A[1])+"anda(75);0",p(A[2])+"M.a=1.57;V.T.corpo.a=1.57;anda(100);0",p(A[3])+"anda(75);0"]
r=subprocess.run(['timeout','108','python3','/tmp/q1.py','393','700','3']+js,capture_output=True,text=True).stdout
for l in r.splitlines():
    if 'ERR_' not in l and l!='0': print(l[:300])
