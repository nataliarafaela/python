sofia_calcados=[]

produto1 = {"nome":"sandalia","preco":150,"estoque":5}
produto2 = {"nome":"sapatilha", "preco":100 ,"estoque":3}

sofia_calcados.append(produto1)
sofia_calcados.append(produto2)

for produto in sofia_calcados:
    print(f"Produto:{produto['nome']} |Preço:{produto['preco']} |Estoque:{produto['estoque']}")
    
sofia_calcados[0]["estoque"] = 10

for produto in sofia_calcados:
    print(f"Produto:{produto['nome']} |Preço:{produto['preco']} |Estoque:{produto['estoque']}")


    