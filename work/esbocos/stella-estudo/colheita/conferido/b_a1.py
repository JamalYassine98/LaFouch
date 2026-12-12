from add import add
add("a", 6, "cliente pede para esperar enquanto atende o telefone", [6], ["afirma estado do sistema: 'o atendimento fica guardado'"])
add("a", 14, "cliente acha que óculos ficam feios nele", [0, 6], ["'Duvido muito' contradiz o cliente, soa seco", "'Seu rosto tem charme': a Luna não vê o rosto, elogio falso"])
add("a", 17, "cliente mostra uma foto de referência", [3, 7], ["promete olhar/observar a foto; não se sabe se o robô recebe imagem", "idem 'vamos olhar juntos'"], dono="O robô consegue receber/ver foto de referência? Se não, as respostas 0,1,3,7,8 (pedem para enviar/olhar) prometem algo que não existe.")
add("a", 19, "cliente quer algo leve", [5], ["'peço atenção a esse ponto': a quem? soa falso/estranho"])
add("a", 21, "cliente diz que tem alergia a certos materiais", [2, 9], ["conselho médico ('converse com seu médico')", "promete peça 'mais segura' para alergia"])
add("a", 35, "cliente pergunta se comprar pelo celular é seguro", [2], ["conselho financeiro/insinua risco: 'prefira se informar antes de pagar'"])
add("a", 41, "cliente muda de ideia depois de decidir", [6], ["'melhor decidir agora' soa como pressão e é estranho"])
add("a", 42, "cliente está arrependido", [9], ["promete solução ('vamos achar uma saída') que a frase não pediu; política de troca desconhecida"])
