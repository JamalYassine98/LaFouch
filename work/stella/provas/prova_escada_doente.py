"""A SAÚDE DE CADA MOTOR, e QUEM SERVE A CADA USO (motores.saude · motores.escada · custo.soplano). Um motor que falhou três vezes seguidas fica de fora dez minutos, em todas as máquinas, e volta
sozinho; e quem precisa de um motor diz o que aquilo é, nunca o nome do motor."""
from de_mentira import caso, fim
import glob, os, re, time
import casa, cotas, escada
from escada import motores, quem_paga, saude_dos_motores as saude, uma_pergunta

OS_DE_HOJE = motores.cfg
CHAMOU, DIZ = [], {}


def motor(d, texto, imagens=(), prazo=None, bolso=None, de_novo=False):
    CHAMOU.append(d['nome']); disse = DIZ.get(d['nome'], '{"resposta": "ok"}')
    if isinstance(disse, Exception): raise disse
    return disse, None


def esquece(): saude.AQUI.clear(); saude._LIDO[:] = [0.0, {}]; CHAMOU.clear()       # como outra máquina, que só sabe o que está na nuvem


uma_pergunta.pergunta = motor; cotas.pode = lambda *a, **k: True
os.environ['GROQ_API_KEY'] = 'mentira'; CHAVE = ['GROQ_API_KEY']; DOIS = ('Torto', 'Groq'); uma_pergunta.cfg = lambda: {'degraus': [{'nome': 'Torto', 'tipo': 'openai', 'chave': CHAVE[0]}, {'nome': 'Groq', 'tipo': 'openai', 'chave': 'GROQ_API_KEY'}]}
DIZ['Torto'] = 'isto não é um formulário'

# TRÊS VEZES SEGUIDAS
for _ in range(3): escada.pensa('x', ordem=DOIS)
r = escada.pensa('x', ordem=DOIS)
caso('falhou três vezes: na quarta nem é perguntado, e o seguinte responde', CHAMOU.count('Torto') == 3 and r['degrau'] == 'Groq' and any('falhou 3 vezes' in c for c in r['caminho']), (CHAMOU, r['caminho']))
esquece(); caso('a outra máquina também sabe (vai à nuvem)', saude.doente('Torto'))
saude._guarda('Torto', time.time() - 1); esquece(); escada.pensa('x', ordem=DOIS)
caso('passados os dez minutos, ele volta a ser perguntado', CHAMOU[:1] == ['Torto'], CHAMOU)
esquece(); saude._guarda('Torto', 0); [f('Torto') for f in (saude.falhou, saude.falhou, saude.acertou, saude.falhou, saude.falhou)]
caso('um acerto zera a conta', not saude.doente('Torto'))
esquece(); CHAVE[0] = 'OUTRA_KEY'
for _ in range(4): r = escada.pensa('x', ordem=DOIS)
caso('não ter a chave aqui não é doença dele: nem é perguntado', not saude.doente('Torto') and 'Torto' not in CHAMOU and 'sem a chave OUTRA_KEY' in r['caminho'][0], (saude.AQUI, r['caminho']))

# QUEM SERVE A CADA USO: ninguém resolve, e a escada anda por todos os que aquele uso permite
uma_pergunta.cfg = OS_DE_HOJE; quem_paga.bolso = lambda *a, **k: 'mes'; DIZ.clear()
def anda(uso): esquece(); escada.pensa('x', aceita=lambda r: False, uso=uso); return list(CHAMOU)
caso('a conversa é do Groq', anda('conversa') == ['Groq'], CHAMOU)
caso('o estudo, nunca: a cota dele é a dos clientes', anda('estudo') == ['Haiku', 'Sonnet', 'Opus'], CHAMOU)
caso('o estudo difícil começa um degrau acima', anda('estudo difícil') == ['Sonnet', 'Opus'], CHAMOU)
caso('o trabalho de dentro vai primeiro ao Claude mais barato', anda('dentro') == ['Haiku', 'Groq'], CHAMOU)
quem_paga.bolso = lambda *a, **k: None; esquece(); r = escada.pensa('x', uso='dentro')
caso('e ao Groq, só com o Claude fora', CHAMOU == ['Groq'] and r['degrau'] == 'Groq', r['caminho'])
esquece(); r = escada.pensa('x', uso='estudo'); caso('no estudo, com o Claude fora, ninguém responde', CHAMOU == [] and r['resposta'] is None, r['caminho'])
DIZ['Groq'] = motores.Pula('a cota do Groq acabou hoje'); esquece(); r = escada.pensa('x', uso='conversa')
caso('na conversa, sem o Groq, a escada diz que ninguém respondeu: quem chama o Claude é a conversa', CHAMOU == ['Groq'] and r['resposta'] is None, r['caminho'])
DIZ.clear(); esquece(); escada.pensa('x', [b'foto'], ate='Groq'); caso('com foto, e só o de graça: o Groq a olha', CHAMOU == ['Groq'], CHAMOU)

soltos = [os.path.relpath(p, casa.stella()) for p in glob.glob(casa.stella('**', '*.py'), recursive=True) if os.sep + 'provas' + os.sep not in p and os.sep + 'escada' + os.sep not in p
          and re.search(r'escada\.pensa\([^\n]*\bordem\s*=', open(p, encoding='utf-8', errors='replace').read())]
caso('fora da escada ninguém escolhe um motor pelo nome', not soltos, soltos)
fim()
