from rich import print


class Caneta:
    def __init__(self,cor = "azul"):
        escolha = ""
        match cor.lower().strip():
            case "azul":
                escolha = "[blue]"
            case "vermelho" | "vermelha":
                escolha = "[red]"
            case "verde":
                escolha = "[green]"
            case _:
                escolha = "[white]"
        self.cor = escolha
        self.tampada = True

    def escrever(self,mensagem):
        if self.tampada:
            print(f":prohibited: A {self.cor}caneta[/] está tampada! ")
        else:
            print(f'{self.cor} {mensagem}[/]')

    def quebrar_linha(self,qtd=1):
        print(f'\n' * qtd, end = '')

    def tampar(self):
        self.tampada = True

    def destampar(self):
        self.tampada = False

c1= Caneta("azul")
c2= Caneta("verde")
c3 = Caneta("vermelha")


c1.destampar()
c2.destampar()

c1.escrever("Olá mundo!")
c2.escrever("Funciona")
c3.escrever("Deu certo!")

