import json,re,sys
pat=re.compile(r'\d|R\$|US\$|G\$|reais|dólar|euro|guaraní|\bhoras?\b|\bdias?\b|\bminutos?\b|amanhã|segunda|sexta|sábado|domingo|garantia|estoque|frete|desconto|grátis|gratuito|aprovad|recebi|chegou|enviado|despachad|rastre|\b[A-Z][a-z]{3,}\b(?<!Claro)(?<!Entendido)',re.I)
for f in sys.argv[1:]:
    for i,l in enumerate(open(f)):
        d=json.loads(l)
        for j,r in enumerate(d['respostas']):
            m=re.findall(r'\d+|R\$|G\$|US\$|reais|guaran|horas?\b|minutos?\b|amanh|estoque|garantia|frete|desconto|gr[aá]tis|despach|rastre|\bpedido\s+\w+|já (foi|est[aá]|chegou)|prazo',r,re.I)
            if m: print(f[5:9],i,j,m[:3],r[:110])
