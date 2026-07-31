from rich import print
from rich.panel import Panel

#Declaração de Classe
class Churrasco:
    def __init__(self,titulo,quant):
        self.titulo = titulo
        self.quant = quant
        self.consum = 400
        self.preco = 82.40

    def analisar(self):
        kilos = self.consum / 1000
        totalcarne = (self.quant * self.consum)/1000
        valor = self.preco * totalcarne
        valorpp = valor/self.quant
        print(Panel(f"""Analisando [green]{self.titulo}[/] com [blue]{self.quant} convidados[/] \nCada participante comerá {kilos}kg e cada KG custa R${self.preco} \nRecomendo [blue]comprar {totalcarne}Kgs[/] de carne \nO custo total será de [green]R${valor:.2f}[/] \nCada pessoa pagará [yellow]R${valorpp}[/] para participar.""",title=self.titulo))

#Declaração de Objetos
c1 = Churrasco("Churra dos Amigos", 100)
c1.analisar()
