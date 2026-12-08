# O ESTUDO DE PROVA do pedido "estuda" (PC 08/12): o menor estudo que mostra o caminho inteiro — roda na cópia dos estudos, recebe os
# args e a pasta dos dados (ESTUDO_DADOS), escreve aos poucos (o .log ao vivo) e usa a placa (torch com CUDA).
#   pedido: {"acao": "estuda", "dados": {"commit": "<main>", "script": "work/esbocos/pedido-estudar/teste_placa.py", "args": ["3"]}}
import os, sys, time
print('estudo', os.environ.get('ESTUDO_ID'), '· dados em', os.environ.get('ESTUDO_DADOS'), '· args', sys.argv[1:], flush=True)
print('rodando em', os.path.abspath(__file__), flush=True)
try:
    import torch
    ok = torch.cuda.is_available()
    print('placa:', torch.cuda.get_device_name(0) if ok else 'SEM CUDA', flush=True)
    if ok:
        a = torch.randn(4096, 4096, device='cuda'); t = time.time(); b = (a @ a).sum().item(); torch.cuda.synchronize()
        print('conta na placa: %.1f ms' % (1000 * (time.time() - t)), flush=True)
except ImportError: print('sem torch neste python', flush=True)
for i in range(int(sys.argv[1]) if sys.argv[1:] else 3):
    print('passo', i + 1, flush=True); time.sleep(1)
print('fim do estudo', flush=True)
