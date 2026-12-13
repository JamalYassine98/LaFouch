# Setor gesto (03/12/2026)
O dono grava um gesto (5 s, de frente) e o robô faz o mesmo, com o rosto dele. Ferramenta: LivePortrait (KwaiVGI/KlingTeam,
licença aberta), em D:\Argus\ferramentas\liveportrait (código + pretrained_weights), venv próprio em ...\liveportrait\venv.
- Pedido (caixa/pedidos/<id>.json): {"id", "setor": "gesto", "retrato": "retrato.jpg", "referencia": "referencia.mp4"};
  os dois arquivos ficam em caixa/gesto/<id>/. O resultado volta em caixa/resultados/<id>/ (o vídeo e resultado.json).
- Na 1ª vez o plantão PREPARA o venv sozinho (python 3.10 do Windows + torch cu124 + requirements_base, sem o gradio).
- Todo pedido passa pelo DETALHE (detalhe.py, sozinho): o movimento vem da ferramenta e o detalhe fino do retrato aprovado; o vídeo final é gesto.mp4.
- LAÇO (12/12): `"laco": segundos` no pedido = o movimento da referência vai e volta num tempo cosseno e o vídeo começa e termina no
  retrato aprovado EXATO (detalhe.py, âncora de 0,5 s nas pontas); a escala do rosto fica a do retrato. Usado no calmo vivo do Argus.
- Grátis, no PC. Só cabeça e rosto; viradas grandes deformam. O aro do Argus entra depois pelo rosto.py.
