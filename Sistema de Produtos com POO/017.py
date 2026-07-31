from rich import print
from rich.panel import Panel


#Declaração de Classe
class Produto:
    def __init__(self,nome,preco):
        self.nome = nome
        self.preco = preco

    def etiqueta(self):
        conteudo = f'{self.nome.center(30, ' ')}'
        conteudo += f'{'-' * 30}'
        precof = f'R${self.preco:,.2f}'
        conteudo += f'{precof.center(30,'-')}'
        etiqueta = Panel(conteudo, title="Produto",width=35)
        print (etiqueta)


#Declaração de Objeto
p1 = Produto("Iphone 17", 2500)
p2 = Produto("Notebook", 8000)
p1.etiqueta()
p2.etiqueta()