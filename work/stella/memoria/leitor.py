"""O LEITOR: o modelo pequeno que mede o SENTIDO de uma frase (a base aberta multilingual-e5, que a escola ensina). Mora no cérebro do PC: casa.pc_cerebro('intelecto').
    carrega → le (o sentido de cada fala)          cresce · grava: só a escola, quando o ensina (escola/treina)"""
import os
import casa

CAMADAS, LARGURA = 'camadas.pt', 256   # o arquivo das camadas novas, ao lado do modelo · a largura de cada uma


def pasta(): return os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto')


def carrega(onde=None, dispositivo=None):
    """→ (a pasta, o modelo). dispositivo None = a placa, se houver (a escola); 'cpu' = o processador (a conversa), em precisão cheia: a meia, ali, ele não lê"""
    from sentence_transformers import SentenceTransformer
    onde = onde or pasta()
    if not dispositivo:
        try: import torch; dispositivo = 'cuda' if torch.cuda.is_available() else 'cpu'
        except Exception: dispositivo = 'cpu'
    m = SentenceTransformer(onde, device=dispositivo)
    if os.path.isfile(os.path.join(onde, CAMADAS)):   # o que ele aprendeu nas camadas novas volta junto
        import torch; cresce(m).load_state_dict(torch.load(os.path.join(onde, CAMADAS), map_location=dispositivo), strict=False); m.to(dispositivo)   # strict=False: o arquivo só tem as camadas novas
    if dispositivo == 'cpu': m.float()
    return onde, m


def frase(t): return 'query: ' + (t or '').replace('{robo}', '').strip(' ,')   # como ele lê uma frase (o treino e a leitura iguais)
def sentido(modelo, T): return modelo.encode(T, batch_size=64, normalize_embeddings=True, show_progress_bar=False)   # o sentido de cada texto, como está
def le(modelo, falas): return sentido(modelo, [frase(t) for t in falas])   # o sentido de cada fala


# ---------- a escola o ensina
def cresce(modelo, largura=LARGURA):
    """ELE CRESCE POR DENTRO: uma camada nova ao lado de cada uma das dele. O que já sabe fica parado; só as novas aprendem, e nascem caladas (no começo ele é exatamente o de antes).
    Já crescido, são as mesmas, que continuam aprendendo → as camadas novas"""
    import torch
    nn, F = torch.nn, torch.nn.functional
    class Camada(nn.Module):
        def __init__(s, saida):
            super().__init__(); s.saida = saida; d = saida.dense.out_features
            s.desce, s.sobe = nn.Linear(d, largura), nn.Linear(largura, d); nn.init.zeros_(s.sobe.weight); nn.init.zeros_(s.sobe.bias)
        def forward(s, h, entrada):
            h = s.saida.dropout(s.saida.dense(h)); return s.saida.LayerNorm(h + s.sobe(F.gelu(s.desce(h))) + entrada)
    for p_ in modelo.parameters(): p_.requires_grad = False
    camadas = nn.ModuleList()
    for c in modelo[0].auto_model.encoder.layer:
        if not hasattr(c.output, 'sobe'): c.output = Camada(c.output).to(next(c.output.parameters()).device)
        camadas.append(c.output)
    for c in camadas:
        for p_ in (*c.desce.parameters(), *c.sobe.parameters()): p_.requires_grad = True
    return camadas


def grava(modelo, onde):
    """o modelo, no desenho de origem (quem o abre sem as camadas lê o de antes), e as camadas novas à parte (CAMADAS)"""
    import torch
    L = [c for c in modelo[0].auto_model.encoder.layer if hasattr(c.output, 'sobe')]
    novas = torch.nn.ModuleList(c.output for c in L)
    for c in L: c.output = c.output.saida
    try: modelo.save(onde)
    finally:
        for c, n in zip(L, novas): c.output = n
    if L: torch.save({k: v for k, v in novas.state_dict().items() if not k.split('.')[1] == 'saida'}, os.path.join(onde, CAMADAS))
