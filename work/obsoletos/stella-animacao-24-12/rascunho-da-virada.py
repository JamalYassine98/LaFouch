"""Os rascunhos da virada: entre dois desenhos do Flow, a cabeca no lugar exato do meio do caminho; o Flow passa a limpo.
python3 rascunho-da-virada.py pasta"""
import sys,os,numpy as np,cv2
import ossos as O
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True); p=lambda c,a:c*a[...,None]+np.array([0,255,0.])*(1-a[...,None])
    for n,(v,r) in enumerate(O.MEIOS,1): s=O.lugar_(v,r); cv2.imwrite(f'{sys.argv[1]}/{n:02d}.png',(p(*O.leva(v,s))*(1-r)+p(*O.leva(v+1,s))*r).clip(0,255).astype(np.uint8)); print(n,round(s,3),O.CHAVES[v],'->',O.CHAVES[v+1])
