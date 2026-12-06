Claude, você é o PC. Rode `python3 tools/status.py ler PC`. Tarefa do dono (06/12 11:49): TESTE DA FALA ANIMADA DO ARGUS — o 1º passo
das animações "infinitas" (leia work/esbocos/animacao/ESBOCO.md e work/stella/ferramentas/gesto/LEIA.md). Grátis, só na placa do PC.
A placa reveza com a régua da voz: não pare a da voz no meio de um passo.
1. LICENÇA PRIMEIRO: confira a licença do gerador de fala por áudio sobre o LivePortrait (comece pelo ditto-talkinghead; se a licença
   não servir para uso na loja ou ele não rodar em 8 GB, tente o próximo da família LivePortrait — ex. JoyVASA — e diga qual e por quê).
   Nada pago; nada de TensorRT se complicar: o caminho PyTorch serve para medir.
2. INSTALAR no lugar das ferramentas da Stella no PC (ao lado do LivePortrait), venv próprio, sem mexer no venv do LivePortrait nem no
   das vozes. Pesos baixados uma vez.
3. TESTAR com o retrato aprovado do Argus (work/stella/robos/argus/identidade/argus.jpg) e 3 falas da VOZ DO ARGUS (gere pelo Qwen /
   VOZ.bat, a voz aprovada): PT "Senhor, a venda não salvou. Já sei a causa." · ES "Revisé las veintisiete pantallas, y todas están
   iguales al boceto aprobado." · PT "O senhor quer que eu chame a equipe do aplicativo agora, ou prefere olhar primeiro?"
4. MEDIR: segundos de geração por segundo de vídeo, memória de vídeo no pico, e a régua do rosto (work/stella/ferramentas/gesto/regua.py:
   deformação, tremido, detalhe, serrilhado, boca) em cada vídeo. Passe também pelo detalhe.py se o vídeo perder nitidez.
5. MOSTRAR: um vídeo lado a lado por fala (retrato parado × falando, com o áudio) numa pasta do PC e um relatório curto em
   work/esbocos/animacao/RELATORIO-1.md (números; sem segredo). Diga ao dono onde estão os vídeos para ele ver e julgar.
6. Commit do que for código/relatório (nunca pesos nem vídeos grandes no repositório), status fim e SUBA o ramo para o GitHub.
