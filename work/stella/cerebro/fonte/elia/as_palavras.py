"""AS PALAVRAS DE UMA FRASE, para procurar: todas · as que dizem alguma coisa · e as que só servem para perguntar, aceitar ou ligar, que não são do assunto.

Quem entende o que ele quer é o Intelecto: aqui nenhuma palavra adivinha nada. Elas só saem da frente, para se medir o que sobra."""
import re
import casa
from intelecto import lista

# ── AS QUE NÃO SÃO DO ASSUNTO ─────────────────────────────────────────────────────────────────────────

DE_PERGUNTAR = set('versiculo verso biblia biblico biblica escritura escrito passagem trecho texto frase ditado livro capitulo palavra qual quai cual onde donde aquele aquela aquel aquella parecido lembra lembro esqueci procura '
                   'procurar acha achar encontra encontrar mostra mostrar muestra sabe saber quero quer quiero elia diz dizia dice decia fala falava habla falar sobre existe significa explica explicar gostaria '
                   'quem quien foi fue era eram foram conta contar cuenta historia escrita escreveu escreveram lingua idioma original'.split())
DE_ACEITAR = DE_PERGUNTAR | set('vamo bora dale ler leer repete repite repetir pergunta pregunta prefiro prefiero escolhe escolher escolha elige elija elegir elijame sim mim pode puede'.split())      # aceitar, repetir, ou deixar que ela escolha
DE_LIGAR = set('a o e as os um uma el la los las un una y es de do da del em na no en que como se me esta ta fica tem tiene sale sai isso isto essa esse este eso esto so mesmo sera por favor'.split())      # as pequenas em volta
DE_CONTAR = set('dono pergunta perguntou pede parte contexto entender parabola aconteceu respondeu responder resposta momento motivo jesus cristo deus dizer falou disse quis fez fazer quando porque como sobre detalhe explique explicacao entenda entendeu mostre conte diga saiba fale '
                'mostrado mostrada mostrou citado citada citou mencionado mencionada lido lida leu dito dita anterior apresentado apresentada esta fica aparece queda professora elia significado localizacao cidade'.split())      # como o Intelecto conta uma pergunta: não é da história
EM_VOLTA = set('dizer decir quiere aqui nao entendi entendo hoje hoy mesmo mesma entao exatamente'.split())      # o que se diz em volta de uma palavra, ou de um nome, para perguntar dele
DE_CONTAR_UM_NOME = DE_CONTAR - {'jesus', 'cristo', 'deus'} | EM_VOLTA      # o mesmo, quando se procura um nome: esses três também são nomes
DE_DUVIDAR = DE_CONTAR | EM_VOLTA | set('tem ter tenho precisa preciso deve devo pode posso ainda agora sempre'.split())      # "a mulher tem que usar véu, então?" e "a mulher precisa usar véu hoje?" são a mesma dúvida
DE_UM_ASSUNTO = set('nao ter tenha tenham tenhamos tem algum alguma para com sem mais muito haver deus senhor gente devemos deve no tener tenga tengamo tengamos hay algun alguno que debemos'.split())      # em volta de um assunto só: "não ter medo", "Deus cuida da gente"
DE_UM_TEXTO = set('onde donde aquele aquela aquel aquella versiculo verso biblia biblico biblica escritura escrito passagem trecho ditado dicho refran'.split())      # ele perguntou de uma frase, ou de um texto


# ── AS PALAVRAS ───────────────────────────────────────────────────────────────────────────────────

def todas(t):
    """todas, também as que ligam: a ordem se mede com elas"""
    return re.findall(r'[a-z0-9]+', casa.sem_acento(str(t or '')).lower())


def que_dizem(t):
    """as que dizem alguma coisa, na ordem: as de sempre (intelecto.lista), e as curtas que na Bíblia são nome ou assunto (Jó, Ló, fé, pó, Ur…). Elias e Judas ficam inteiros: sem o "s" seriam a Elia e Judá"""
    P = re.split(r'(?<![-\w])([jl]ó|fé|p[éó]|lã|ur|elias|judas)(?!\w)', str(t or ''), flags=re.I)
    return [w for i, x in enumerate(P) for w in ([casa.sem_acento(x).lower()] if i % 2 else lista(x))]


def do_assunto(t):
    """as que dizem alguma coisa, sem as de perguntar"""
    return set(que_dizem(t)) - DE_PERGUNTAR


def sem(menos, t): return ' '.join(w for w in re.findall(r'\w+', str(t or '')) if casa.sem_acento(w).lower() not in menos)


def miolo(frase):
    """o que ele lembra, sem o que se diz para perguntar: o que está entre aspas; senão, a frase sem as pontas de pergunta ("como é aquele que diz que …" · "…, em que versículo está?")"""
    f = str(frase or ''); entre_aspas = re.findall(r'[“"«]([^”"»]{6,})[”"»]', f)
    if entre_aspas: return max(entre_aspas, key=len)
    T = [(m.group(), *m.span()) for m in re.finditer(r'[a-z0-9]+', casa.sem_acento(f).lower())]; de, ate = 0, len(T); fora = DE_PERGUNTAR | DE_LIGAR
    while de < ate and T[de][0] in fora: de += 1
    while ate > de and T[ate - 1][0] in fora: ate -= 1
    if not any(w in DE_PERGUNTAR for w, _, _ in T[:de]): de = 0      # sem palavra de pergunta, a ponta é do texto ("o SENHOR é meu pastor")
    if not any(w in DE_PERGUNTAR for w, _, _ in T[ate:]): ate = len(T)
    return f[T[de][1]:T[ate - 1][2]] if de < ate and len(f) == len(casa.sem_acento(f)) else f
