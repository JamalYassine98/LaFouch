# LER A MESA (OFICINA 09/12): as últimas N mensagens da mesa em que a sessão está — para o olho ver a conversa inteira, não só o que é novo.
import sys, os, json
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/tools'); import mesa
sys.path.insert(0, os.path.dirname(mesa.AO_VIVO)); import ao_vivo as A
s = mesa.sessao(sys.argv[1] if len(sys.argv) > 1 else 'OFICINA'); c = json.load(open(A._arq_porta(s)))['codigo']
S = A.SalaNuvem(c, sessao=s); S.entra()
for m in S.mensagens()[-int(sys.argv[2] if len(sys.argv) > 2 else 30):]:
    print(m.get('em', '')[11:19], 'DONO' if m.get('de') == 'dono' else (m.get('sessao') or 'claude'), ':', m.get('texto', '')[:400])
