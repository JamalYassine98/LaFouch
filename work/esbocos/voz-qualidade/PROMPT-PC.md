Claude, você é o PC. Rode `python3 tools/status.py ler PC`. Tarefa nova do dono (06/12 10:09): A RÉGUA DE QUALIDADE DA VOZ —
"quero minha régua inteligente o suficiente para nunca mais gerar vozes robóticas para os meus robôs". Leia antes
work/esbocos/voz-qualidade/ESBOCO.md e TEXTO-ESTUDO.md (o texto e as 13 frases) e o LEIA.md de work/stella/ferramentas/voz.
REGRA DE OURO: a voz do Claude NÃO é copiada nem clonada (dono 05/12 15:35). As gravações servem só para MEDIR; ficam só em
D:\Stella\ferramentas\voz\aprendizado\espelho-claude\ (nunca no repositório, que é público). No projeto entram só os NÚMEROS.

1. GRAVAR (com o dono): grave o som que SAI do Windows (WASAPI loopback, sem microfone), 48 kHz, com o python das vozes
   (venv-voz) + o pacote soundcard. Teste 5 s com um vídeo tocando e confira que não é silêncio. Diga ao dono "pode começar":
   ele pede no modo de voz do Claude para ler o texto em português, depois o de espanhol, depois as 13 frases. Pare quando ele
   disser que acabou. Se a placa não deixar o loopback, avise e proponha outro caminho (não grave pelo microfone sem perguntar).
2. CORTAR E CONFERIR: corte frase por frase pelas pausas; o Whisper (regua/sons.py) transcreve cada pedaço e casa com a frase
   do texto (o modo de voz pode trocar uma palavra: vale o que foi FALADO). Descarte pedaço sem frase certa. Guarde os pedaços
   no espelho-claude\ com um indice.json (frase, língua, arquivo).
3. MEDIR: rode em cada pedaço TODAS as medidas que a régua já tem (regua/medidas.py, ritmo.py, natural.py, sons) e as que faltam
   para as qualidades do dono — entonação (quanto o tom sobe e desce, em semitons), final que pousa × pergunta que sobe,
   ênfase (a palavra mais forte cai na importante?), respiração (onde e quanto pausa), ritmo que varia (nPVI, velocidade por
   frase), som limpo (fundo, estalos). Faça as faixas (10%/50%/90%) por língua: regua/espelho_qualidade_<lingua>.json (só números).
4. COMPARAR COM O ARGUS: gere o Argus (Qwen, VOZ.bat, a voz aprovada) lendo as MESMAS frases; meça igual; faça a tabela de
   quais números mais separam Claude × Argus (o que deixa o Argus robótico). Isso vira o relatório
   work/esbocos/voz-qualidade/RELATORIO-1.md (números e gráficos, sem áudio do Claude).
5. OUVIDO DO DONO (às cegas): monte 8 pares (Claude × Argus, mesma frase, ordem sorteada, nomes A/B) numa pasta do PC e um
   jeito simples de ele responder "qual soa robótico". As respostas confirmam (ou não) os números — os que não concordarem com
   o ouvido saem. O que concordar entra na régua (confere.py) como faixa de QUALIDADE, a mesma para os seis robôs; regua/aprende.py
   continua aprendendo com cada "bom/ruim" do dono.
6. Provas da régua verdes (parteV1_voz e as do setor), commit (sem áudio do Claude), status fim, e um relatório curto ao dono:
   o que foi medido, o que separa uma voz robótica de uma boa, e o que muda na próxima geração do Argus.
Sem gasto (tudo grátis no PC). Nada de ElevenLabs. Em partes: avise o dono ao fim de cada passo.
