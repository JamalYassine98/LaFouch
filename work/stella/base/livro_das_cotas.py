"""▤ O LIVRO DAS COTAS, na casa dela na nuvem (lafouch-stella: stellaCotas/<página>): uma página por período, somada pelo PC e pela nuvem ao mesmo tempo, sem que uma conta
apague a outra (a soma quem faz é a própria nuvem). Os avisos que saem dele vão à Central, no escritório (stellaPendencias), onde o app os lê.

Quem decide o que se escreve aqui é cotas.py. Não deu para ler nem para escrever: IOError."""
import json, urllib.error, urllib.request
import casa, valores


class LivroNaNuvem:
    """cracha(projeto) → o de quem gasta, para aquele projeto"""
    LIVRO, CENTRAL = casa.firestore(casa.CASA_NUVEM), casa.firestore(casa.ESCRITORIO)
    def __init__(self, cracha): self.cracha = cracha

    def chama(self, metodo, url, corpo=None):
        try: cracha = self.cracha(url.split('/projects/', 1)[1].split('/', 1)[0])
        except Exception as e: raise IOError('sem o crachá para o livro das cotas (%s)' % str(e)[:160])
        q = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo is not None else None, method=metodo, headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + cracha})
        with urllib.request.urlopen(q, timeout=20) as r: return json.loads(r.read() or b'{}')

    def _escreve(self, documento, **o_que):
        """um pedido só, no projeto em que o documento mora. Já existia, e era para nascer: está bem"""
        nome = documento.split('/v1/', 1)[1]; o_que = {**o_que, **({'transform': {'document': nome, **o_que['transform']}} if 'transform' in o_que else {'update': {'name': nome, **o_que['update']}})}
        try: self.chama('POST', documento.split('/documents/', 1)[0] + '/documents:commit', {'writes': [o_que]})
        except Exception as e:
            if not (getattr(e, 'code', 0) == 409 or 'ALREADY_EXISTS' in str(getattr(e, 'read', lambda: b'')())): raise

    def le(self, pagina):
        try: d = self.chama('GET', self.LIVRO + '/stellaCotas/' + pagina)
        except urllib.error.HTTPError as e:
            if e.code == 404: return {}
            raise
        return {k: float(v) if type(v) is int else v for k, v in valores.do_documento(d, hora=lambda h: None).items()}      # (todo número do livro é com vírgula)

    def soma(self, pagina, campo, quanto):
        self._escreve(self.LIVRO + '/stellaCotas/' + pagina, transform={'fieldTransforms': [{'fieldPath': campo, 'increment': {'doubleValue': float(quanto)}}]})

    def poe(self, pagina, campo, valor):
        self._escreve(self.LIVRO + '/stellaCotas/' + pagina, update={'fields': valores.campos({campo: float(valor) if type(valor) is int else valor})}, updateMask={'fieldPaths': [campo]})

    def pendencia(self, id_, aviso):
        """o aviso que se dá uma vez só: se já foi dado, fica como está"""
        self._avisa(id_, aviso, currentDocument={'exists': False})

    def poe_pendencia(self, id_, aviso):
        """o aviso que muda (a conta sobe): o novo fica no lugar do de antes"""
        self._avisa(id_, aviso)

    def _avisa(self, id_, aviso, **so_se):
        self._escreve(self.CENTRAL + '/stellaPendencias/' + id_, update={'fields': valores.campos({k: v if isinstance(v, bool) else str(v) for k, v in aviso.items()})},
                      updateTransforms=[{'fieldPath': 'em', 'setToServerValue': 'REQUEST_TIME'}], **so_se)


class LivroNaMemoria:
    """o mesmo livro, sem a nuvem: para conferir as contas (work/stella/provas). fora = True: como se ela não respondesse"""
    def __init__(self): self.pag, self.pend, self.fora = {}, {}, False
    def _aberto(self):
        if self.fora: raise IOError('sem acesso ao livro')
    def le(self, pagina): self._aberto(); return dict(self.pag.get(pagina, {}))
    def soma(self, pagina, campo, quanto): self._aberto(); p = self.pag.setdefault(pagina, {}); p[campo] = p.get(campo, 0) + quanto
    def poe(self, pagina, campo, valor): self._aberto(); self.pag.setdefault(pagina, {})[campo] = valor
    def pendencia(self, id_, aviso): self._aberto(); self.pend.setdefault(id_, aviso)
    def poe_pendencia(self, id_, aviso): self._aberto(); self.pend[id_] = aviso
