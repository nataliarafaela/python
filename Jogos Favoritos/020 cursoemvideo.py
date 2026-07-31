from idlelib.editor import keynames

from rich import print
from rich.panel import Panel


class Gamer:
    def __init__(self,nome,nick):
        self.nome = nome
        self.nick = nick
        self.favoritos =  list()

    def add_favoritos(self,game):
        self.favoritos.append(game)
        self.favoritos = sorted(self.favoritos, key= str.lower)

    def ficha(self):
        conteudo = f"Nome real: [black on blue]{self.nome}[/]"
        conteudo += f"\nJogos Favoritos:"
        for num, game in enumerate(self.favoritos):
            conteudo += f'\n[blue]:video_game:{game}[/]'
        painel = Panel(conteudo, title= f'Jogador: <{self.nick}>',width=40)
        print(painel)


j1 = Gamer("Natália Rafaela", "nikaramani")
j1.add_favoritos("Super Mario")
j1.add_favoritos("Gta San Andreas")
j1.add_favoritos("The sims")
j1.ficha()