lista_cliente = []
opcao = 0
while opcao != 5:
    print("--- MENU DE OPÇÕES ---")
    print("1 - Cadastrar Cliente")
    print("2 - Listar Clientes")
    print("3 - Alterar Cliente")
    print("4 - Excluir Cliente")
    print("5 - Sair")
    opcao = int(input("Digite a opção desejada: "))
    if opcao == 1:
        nome = input("Nome: ")
        lista_cliente.append(nome)
        print(lista_cliente)
    elif opcao == 2:
        for i, cliente in enumerate (lista_cliente):
            print(f"{i}-{cliente}")
    elif opcao == 3:
        clientealterar= int(input("Qual número do cliente que deseja alterar?: "))
        lista_cliente[clientealterar] = input("Qual o nome correto?: ")
    elif opcao == 4:
        clienteexcluir= (input("Qual o nome do cliente que deseja remover?: "))
        lista_cliente.remove(clienteexcluir)
    elif opcao == 5:
        print("Saindo do sistema...")
    else:
        print("Opção inválida, digite uma opção válida")
        