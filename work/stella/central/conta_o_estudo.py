"""CONTA À TELA QUE ELA ESTUDA: quem liga um estudo diz o que é, e quando acaba; o programa dele não precisa lembrar de nada. Cada um numa linha ao lado: quem liga não espera a nuvem."""
import threading


def comeco(materia, nome, faz=None):
    """faz = a cena do quarto (aula_ao_vivo.FAZ); sem ela, 'treino'"""
    def vai():
        import aula_ao_vivo; a = aula_ao_vivo.Aula(materia, nome, 0, faz=faz if faz in aula_ao_vivo.FAZ else 'treino'); a.passo(0); a.solta()
    _ao_lado(vai)


def fim():
    """acabou, pronto, parado ou caído; e o boletim ganha a nota. Veio ruim: o livro volta à folha, para o professor (boletim.volta_a_folha)"""
    def vai(): import aula_ao_vivo, central_stella; aula_ao_vivo.fecha(); central_stella.conta_a_escola()
    _ao_lado(vai); _ao_lado(_o_boletim_veio_ruim)


def _o_boletim_veio_ruim():
    import boletim
    for t in boletim.volta_a_folha(): print('o boletim veio ruim, e o livro volta à folha: ' + t, flush=True)


def _ao_lado(vai):
    def tenta():
        try: vai()
        except Exception: pass
    threading.Thread(target=tenta, daemon=True).start()
