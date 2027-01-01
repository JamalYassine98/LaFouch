"""O LEITOR QUE ESTUDA: o modelo pequeno que mede o sentido das frases, e com que ela acha a ficha certa. Aqui ele abre, estuda, e vai ao cérebro.

    abre (o do cérebro: de_hoje · um de fora: abre) → o que não estuda fica parado → ESTUDA as aulas na placa (estuda) → ◇ passou na prova? → ENTREGA: a completa fica na escola do PC, a meia
    entra no cérebro, com todas as fichas relidas por ele

As aulas: treino_fichas e treino_materiais. A prova: treino_exame. Quem manda estudar: treina e treino_outros. É a página "treino_entrega" do circuito."""
import gc, os, shutil, time
import casa, leitor, indice_do_sentido

if os.name == 'nt' and os.path.isdir(casa.PC_MODELOS): os.environ.setdefault('HF_HOME', casa.PC_MODELOS)      # onde moram os modelos abertos do PC (antes de abrir o primeiro)

PEDACOS = 64      # quanto de cada frase ele lê para estudar


def na_escola(*m): return os.path.join(os.environ.get('STELLA_INTELECTO') or casa.pc_escola(materia='intelecto'), *m)      # onde ficam os treinos completos
def agora(): return time.strftime('%Y%m%d-%H%M')


# ── ABRIR ───────────────────────────────────────────────────────────────────────────────────

def de_hoje():
    """o leitor que está no cérebro, em precisão cheia"""
    _, m = leitor.carrega(); m.float(); return m


def aluno():
    """uma cópia dele, pronta para estudar"""
    m = de_hoje(); m.max_seq_length = PEDACOS; return m


def abre(nome):
    """um modelo aberto, pelo nome ou pela pasta"""
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(nome, device=None)


def professor(nome):
    """um modelo maior, só para ler: em meia precisão, quando ele aceita"""
    m = abre(nome)
    try: m.half()
    except Exception: pass
    m.max_seq_length = PEDACOS; return m


def solta_a_placa():
    """o modelo que já leu sai da placa (quem chama já o largou)"""
    gc.collect()
    try: import torch; torch.cuda.empty_cache()
    except Exception: pass


def para_o_dicionario(modelo):
    """O DICIONÁRIO DE PALAVRAS FICA PARADO (192 dos 278 milhões de números): as aulas ensinam a ler a frase, não palavras novas, e o treino cabe numa máquina pequena"""
    for p_ in modelo[0].auto_model.embeddings.parameters(): p_.requires_grad = False


# ── ESTUDAR ──────────────────────────────────────────────────────────────────────────────────

def estuda(modelo, A, pasta, lote, passo, conta=50, alvo=None, minutos=None, meia=False):
    """ELE ESTUDA AS AULAS, uma volta: a frase chega perto do que ela quer dizer, e longe do que só parece (e do que as outras aulas do lote querem dizer). lote = quantas aulas de cada vez ·
    passo = o tamanho do passo · conta = de quantos em quantos passos ele diz como vai · alvo = a distância certa de cada aula, quando há um professor · minutos = acabou o tempo, para ali
    → (os minutos que levou, os passos que deu)"""
    from sentence_transformers import losses
    from sentence_transformers.trainer import SentenceTransformerTrainer
    from sentence_transformers.training_args import SentenceTransformerTrainingArguments
    from transformers import TrainerCallback
    from datasets import Dataset
    class Relogio(TrainerCallback):
        def on_step_end(self, args, state, control, **k):
            if minutos and time.time() - comeco > minutos * 60: control.should_training_stop = True
    D = Dataset.from_dict({'anchor': [a for a, _, _ in A], 'positive': [p for _, p, _ in A], 'negative': [n for _, _, n in A], **({'label': [float(x) for x in alvo]} if alvo is not None else {})})
    como = SentenceTransformerTrainingArguments(output_dir=pasta, num_train_epochs=1, per_device_train_batch_size=lote, dataloader_pin_memory=False, learning_rate=passo, warmup_ratio=0.1,
                                                logging_steps=conta, save_strategy='no', report_to=[], fp16=meia)
    erro = losses.MultipleNegativesRankingLoss(modelo) if alvo is None else losses.MarginMSELoss(modelo)
    T = SentenceTransformerTrainer(model=modelo, args=como, train_dataset=D, loss=erro, callbacks=[Relogio()])
    comeco = time.time(); T.train(); return (time.time() - comeco) / 60, T.state.global_step


# ── ENTREGAR ─────────────────────────────────────────────────────────────────────────────────

def entrega(modelo):
    """O QUE PASSOU VAI AO CÉREBRO, em meia precisão (a mesma nota, metade do tamanho), com o sentido de TODAS as fichas lido por ele: as lidas por outro não servem. É gravado ao lado, e troca o
    antigo de uma vez: quem lê nunca pega um pela metade. A completa fica na escola"""
    destino = os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto'); novo, velho = destino + '.novo', destino + '.velho'
    shutil.rmtree(novo, ignore_errors=True)
    G = indice_do_sentido.todas(modelo)      # antes da meia: no processador, a meia não lê
    modelo.half(); leitor.grava(modelo, novo); indice_do_sentido.grava(novo, G)
    shutil.rmtree(velho, ignore_errors=True)
    if os.path.isdir(destino): os.replace(destino, velho)
    os.replace(novo, destino); shutil.rmtree(velho, ignore_errors=True)
    print('entregue ao cérebro: %s' % destino)
