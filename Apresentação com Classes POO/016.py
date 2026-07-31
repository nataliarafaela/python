from rich import print

#Declaração de Classe
class Funcionario:
    empresa = "Curso em Video"
    def __init__(self,nome, setor, cargo):
        #Atributos
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    #Metodos
    def apresentacao(self):
        return f" :handshake: Olá, sou [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}"

#Declaração de Objetos
c1 = Funcionario("Maria","Admnistração", "Diretora")
print(c1.apresentacao())
c2 = Funcionario("Pedro", "TI", "Programador")
print(c2.apresentacao())