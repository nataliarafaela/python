
#Criando Lista de Clientes (CREATE)
lista_cliente =[]
lista_cliente.append("Natália")
lista_cliente.append("Rafaela")
lista_cliente.append("Carmem")
#Acessando dado dentro da lista (READ)
print (lista_cliente[0])
#Adicionando dado na  lista de Cliente (CREATE)
novo_cliente = input('Digite o nome de um novo cliente: ')
lista_cliente.append(novo_cliente)
print(lista_cliente)
#Atualizando o dado na lista de cliente (UPDATE)
novo_nome=input("Qual o nome correto de Rafaela?")
lista_cliente[1]= novo_nome
print(lista_cliente)
#Removendo o dado (DELETE)
nome_remover = input("Qual nome deseja excluir?: ")
lista_cliente.remove(nome_remover)
print(lista_cliente)


