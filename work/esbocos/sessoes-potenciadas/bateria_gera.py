# O GRÁFICO DA BATERIA (dono 12/12: "Não tem um gráfico que mostra e explica se a bateria realmente funciona nos cálculos?"): roda sobre a
# conversa desta máquina (tools/bateria.py) e grava bateria-medida.png aqui do lado. Uso: python3 work/esbocos/sessoes-potenciadas/bateria_gera.py
import sys, json
sys.path.insert(0, '/home/claude/lafouch/tools'); import bateria as B
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
a = B.conversa(); T = []; tam, ligou = B.leitura(a, T)
# os fins de tarefa (para a média que a regra nova usa, passo a passo)
fins, com = [], None
for i, l in enumerate([l for l in open(a, encoding='utf-8', errors='ignore')]): pass
tam2, idx, com = [], [], None
for l in open(a, encoding='utf-8', errors='ignore'):
    try: m = json.loads(l).get('message')
    except ValueError: continue
    if not isinstance(m, dict): continue
    u = m.get('usage')
    if u: tam2.append(1)
    c = ' '.join(json.dumps(x.get('input', {})) for x in m.get('content') if isinstance(x, dict) and x.get('type') == 'tool_use') if tam2 and isinstance(m.get('content'), list) else ''
    if 'status.py comeco' in c: com = len(tam2) - 1
    if 'status.py fim' in c and com is not None: fins.append((len(tam2) - 1, len(tam2) - 1 - com)); com = None
P = tam[ligou]; k = list(range(len(tam)))
R = B.mede(tam, ligou)['R']
G, g = [], 0
for i in k:
    if i > ligou: g += B.LER * max(0, tam[i] - P)
    G.append(g if i >= ligou else None)
N = [R / (B.LER * (tam[i] - P)) if i > ligou and tam[i] > P else None for i in k]
F = []
for i in k:
    d = [n for (j, n) in fins if j <= i]; F.append(sum(d) / len(d) if d else None)
velha = next(i for i in k if G[i] is not None and G[i] >= R)
BL, OR, TX, T2, GR = '#257de0', '#f47230', '#191919', '#666666', '#bdbdbd'
plt.rcParams.update({'font.size': 13, 'axes.edgecolor': GR, 'axes.labelcolor': T2, 'xtick.color': T2, 'ytick.color': T2, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(3, 1, figsize=(9, 15), dpi=150)
fig.suptitle('A bateria, medida nesta conversa (ESBOCO, 12/12)', fontsize=17, color=TX, x=0.03, ha='left', fontweight='bold')
# 1
a1 = ax[0]; a1.plot(k, [t / 1000 for t in tam], color=BL, lw=2.2, label='esta conversa (cada passo relê tudo)')
a1.plot(k[ligou:], [P / 1000] * len(k[ligou:]), color=OR, lw=2.2, ls='--', label='a sessão nova trabalharia neste peso')
a1.fill_between(k[ligou:], [P / 1000] * len(k[ligou:]), [t / 1000 for t in tam[ligou:]], color=BL, alpha=.12)
a1.set_title('1 · O peso de cada passo (mil tokens)', loc='left', color=TX, fontsize=14)
a1.annotate('me liguei aqui\n(passo %d, %dk)' % (ligou, P // 1000), (ligou, P / 1000), (ligou + 8, P / 1000 - 55), color=T2, arrowprops=dict(arrowstyle='-', color=GR))
a1.text(k[-1], tam[-1] / 1000 + 6, '%dk' % (tam[-1] // 1000), color=BL, ha='right'); a1.text(len(k) * .55, P / 1000 + 12, 'a faixa azul = o "a mais"\nque cada passo custa aqui', color=T2)
a1.legend(frameon=False, loc='upper left'); a1.set_xlabel('passo')
# 2
a2 = ax[1]; a2.plot(k, [x / 1000 if x is not None else None for x in G], color=BL, lw=2.2, label='o já gasto a mais (G)')
a2.axhline(R / 1000, color=OR, lw=2.2, ls='--', label='o custo de nascer (R = %dk)' % (R // 1000))
a2.axvline(velha, color=GR, lw=1); a2.text(velha + 2, R / 1000 * .35, 'a regra ANTIGA\nmandou renascer\n(passo %d)' % velha, color=T2)
a2.set_title('2 · A regra antiga: já gasto ≥ nascer — olha para trás', loc='left', color=TX, fontsize=14)
a2.legend(frameon=False, loc='upper left'); a2.set_xlabel('passo')
# 3
a3 = ax[2]; a3.plot(k, N, color=BL, lw=2.2, label='passos para renascer se pagar (N)')
a3.plot(k, F, color=OR, lw=2.2, ls='--', label='passos que faltam: a média das tarefas (F)')
a3.axhline(60, color=GR, lw=1, ls=':'); a3.text(k[ligou] + 2, 32, 'linha pontilhada: a colheita na memória,\n~60 passos (dito pela sessão) → passa de N: renascer', color=T2, fontsize=11)
a3.set_ylim(0, 200); a3.set_title('3 · A regra nova: renascer quando F ≥ N — olha para frente', loc='left', color=TX, fontsize=14)
a3.text(k[-1], N[-1] + 8, 'hoje: %.0f' % N[-1], color=BL, ha='right'); a3.text(k[-1], (F[-1] or 0) + 8, '%.0f' % (F[-1] or 0), color=OR, ha='right')
a3.legend(frameon=False, loc='upper right'); a3.set_xlabel('passo')
fig.text(0.03, 0.01, 'Fonte: o registro desta conversa (tools/bateria.py). Preços estimados nos olhos–PC (08–09/12): reler = 0,05 e\nescrever = 2 vezes o preço de entrada. Não é a fatura em dólares.', color=T2, fontsize=10)
fig.tight_layout(rect=(0, 0.03, 1, 0.97)); import os; fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bateria-medida.png')); print(velha, R, round(N[-1]), F[-1], len(k))
