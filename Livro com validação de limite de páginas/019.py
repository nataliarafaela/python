from rich import print
import time

#Declaração de Classes
class Livro:
    def __init__(self,titulo,paginas):
        self.titulo = titulo
        self.paginas = paginas
        self.atual = 1
        print(f":book: [blue]Você acabou de abrir o livro '[red]{self.titulo}[/red]' que tem [green]{self.paginas}[/green] páginas no total, você agora está na [yellow]página {self.atual}[/yellow]")

    def avancar_paginas(self,valor = 1):
        cont = 0
        for pg in range(0,valor,1):
            if not self.fim():
                self.atual += 1
                print(f'Pág {self.atual} :arrow_forward:', end = '')
                time.sleep(0.2)
                cont += 1
        print(f"Você avançou {cont} páginas [blue] agora está na [yellow]página {self.atual}[/]")
        if self.fim():
            print(f":closed_book: [red]Você chegou ao final do livro '{self.titulo}'[/red]")

    def fim(self):
        if self.atual == self.paginas:
            return True
        else:
            return False
        #ou return True if self.atual == self.paginas else False





#Declaração de Objetos
l1 = Livro("10 coisas que aprendi", 20)
l1.avancar_paginas(5)
l1.avancar_paginas(10)
l1.avancar_paginas(100)