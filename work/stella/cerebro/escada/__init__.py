"""A ESCADA: quem pensa quando a memória não sabe, e de que bolso sai. Começa no motor mais barato que dá conta, e só sobe um degrau quando ele não basta. Ela só escolhe
o motor: o que fazer é de quem pensa. São as páginas "QUANDO A MEMÓRIA NÃO SABE" e "QUEM PAGA" do circuito.

    motores: quem são, quanto custam, quem serve a cada uso · quem_paga: ◈ o plano, os créditos do mês, a reserva · peso e rota: A ESCADA ESCOLHE O MOTOR
    uma_pergunta: sobe a escada · groq_e_claude: o Groq responde, e o Claude decide · pergunta e claude_do_plano: falar com cada um · foto: a que vai junto
    saude_dos_motores: quem está de fora · o_que_deu_certo: ▤ o placar, o que as conferências e o dono ensinaram

O livro das cotas, que soma o que o PC e a nuvem gastam, é de toda a casa: base/cotas.py."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
from .motores import CLAUDE, GRATIS, SEM_PRAZO, avisos, cfg
from .quem_paga import alguem_pode, anota_plano, bateu_limite, chave_do_mes, claude_bin, claude_pode, creditos, plano_cheio, plano_livre, sem_as_chaves, tem_login
from .claude_do_plano import deixa_aberta
from .o_que_deu_certo import anota_dono, anota_olho, anota_pc
from .rota import decide, modelo_sessao
from .uma_pergunta import pensa
from .groq_e_claude import conversa, quem_ensina
