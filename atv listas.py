from colorama import init, Fore, Back, Style

init()


def menu_principal():
    while True:
        print(Back.YELLOW + "=================== MENU PRINCIPAL ===================" + Style.RESET_ALL)
        print(Back.GREEN + "1-" + Style.RESET_ALL + " Cadastro de alunos")
        print(Back.GREEN + "2-" + Style.RESET_ALL + " Despesas")
        print(Back.GREEN + "3-" + Style.RESET_ALL + " Cardápio Lanchonete")
        print(Back.GREEN + "4-" + Style.RESET_ALL + " Estoque Lanchonete")
        print(Back.GREEN + "5-" + Style.RESET_ALL + " Encerrar")

        opcao = int(input("\nEscolha a opção desejada:\n"))

        if opcao == 1:
            cadastro_de_alunos()

        elif opcao == 2:
            despesas()

        elif opcao == 3:
            cardapio_lanchonete()

        elif opcao == 4:
            estoque_lanchonete()

        elif opcao == 5:
            print("Sistema encerrado!")
            break  

        else:
            print("Opção inválida, tente novamente.\n")


def cadastro_de_alunos():

    alunos = []

    while True:
        print(Back.GREEN + "==================== CADASTRO DE ALUNOS ===================="+ Style.RESET_ALL)
        print("_"*60 +"\n")
        print(Back.RED + "1-" + Style.RESET_ALL + " Cadastrar novos alunos")
        print(Back.RED + "2-" + Style.RESET_ALL + " Buscar aluno por nome")
        print(Back.RED + "3-" + Style.RESET_ALL + " Remover aluno")
        print(Back.RED + "4-" + Style.RESET_ALL + " Lista de alunos")
        print(Back.RED + "5-" + Style.RESET_ALL + " Verificar presença de aluno na lista")
        print(Back.RED + "6-" + Style.RESET_ALL + " Comparar nomes (maior e menor)")
        print(Back.RED + "7-" + Style.RESET_ALL + " Alterar nomes para MAIÚSCULOS")
        print(Back.RED + "8-" + Style.RESET_ALL + " Remover último aluno")
        print(Back.RED + "9-" + Style.RESET_ALL + " Encerrar")

        opcao = (int(input("\nSelecione a opção desejada:\n")))

        if opcao == 1:
            nome = input("Digite o nome do aluno:\n")
            alunos.append(nome)
            print(f"{nome.capitalize()} foi cadastrado com sucesso!")

        elif opcao == 2:
            nome = input("Informe o nome do aluno:\n")
            if nome in alunos:
                print(f"{nome}, já está cadastrado e inserido na lista.")
            else:
                print(f"{nome.capitalize()} não está presente na lista.")

        elif opcao == 3:
            nome = input("Insira o nome do aluno que deseja remover:\n")
            if nome in alunos:
                alunos.remove(nome)
                print(f"{nome.capitalize()} removido da lista.")
            else:
                print(f"{nome.capitalize()} não está inserido na lista.")

        elif opcao == 4:
            if alunos:
                print("\nLista de alunos cadastrados:")
            for lista in alunos:
                print("- ", lista.capitalize())
            else:
                print("Nenhum aluno cadastrado.")

        elif opcao == 5:
            nome = input("Insira o nome que deseja buscar na lista:\n")
            if nome in alunos:
                print(f"{nome.capitalize()} está presente na lista.")
            else:
                print(f"{nome.capitalize()} não se encontra na lista.")

        elif opcao == 6:
            if alunos:
                print("Maior nome:", max(alunos, key=len).capitalize())
                print("Menor nome:", min(alunos, key=len).capitalize())
            else:
                print("Lista vazia.")

        elif opcao == 7:
            if alunos:
                print("Nomes em MAIÚSCULO:")
            for nomes in alunos:
                print("- ", nomes.upper())
            else:
                print("Nenhum aluno cadastrado.")

        elif opcao == 8:
            if alunos:
                removido = alunos.pop()
                print(f"Aluno removido: {removido.capitalize()}")
            else:
                print("Aluno não encontrado.")

        elif opcao == 9:
            print("Sistema encerrado!")
            break

        else:
            print("Opção inválida. Tente novamente.")

## DESPESAS

def despesas():
    despesas = []
    print(Back.YELLOW + "\n===== CONTROLE DE DESPESAS =====" + Style.RESET_ALL)
    print("Digite os valores das despesas. Digite 0 para encerrar.\n")

    while True:
        valor = float(input("Digite o valor a ser adicionado (digite 0 para finalizar): "))
        despesas.append(valor)

        total = sum(despesas)
        media = total / len(despesas)
        maior = max(despesas)
        menor = min(despesas)

        print("\nResumo das despesas:")
        print(f"1- Adicionar outra despesa")
        print(f"2= Média de gastos")
        print(f"3- Maior despesa")
        print(f"4- Menor despesa")
        print("5- Total das despesas")
        print("0- Encerrar")

        
        opcao = int(input("escolha uma opção:\n"))

        if opcao == 1:
            print(float(input("Digite o valor a ser adicionado (digite 0 para finalizar):\n")))
            despesas.append(valor)
        elif opcao == 2:
            print(f"A média de gastos é de: R$ {media:.2f}")
        elif opcao == 3:
            print(f"O maior gasto foi de: R$ {maior:.2f}")
        elif opcao == 4:
            print(f"O menor gasto foi de: R$ {menor:.2f}")
        elif opcao == 5:
            print(f"O total é de: R$ {total:.2f}")
        else:
            valor == 0
            break

    

# ========================= CARDÁPIO =========================

def cardapio_lanchonete():
    itens = ["Coxinha", "Pastel", "Água", "Refrigerante", "Suco"]
    precos = [6.00, 7.00, 2.00, 5.00, 4.50]
    pedido = []

    print("\n===== CARDÁPIO DA LANCHONETE =====")
    for i in range(len(itens)):
        print(f"{i+1} - {itens[i]} - R$ {precos[i]:.2f}")

    print("\nDigite o número do item desejado. Digite 0 para finalizar o pedido.\n")

    while True:
        escolha = int(input("Escolha o item: "))
        if escolha == 0:
            break
        elif 1 <= escolha <= len(itens):
            pedido.append(precos[escolha - 1])
            print(f"{itens[escolha - 1]} adicionado ao pedido.")
        else:
            print("Opção inválida.")

    if pedido:
        total = sum(pedido)
        print("\n===== RESUMO DO PEDIDO =====")
        for i in range(len(pedido)):
            print(f"- {itens[i]}: R$ {precos[i]:.2f}")
        print(f"\nTotal a pagar: R$ {total:.2f}")
    else:
        print("Nenhum item selecionado.")

#========================= CONTROLE DO ESTOQUE =========================
def estoque_lanchonete():
    estoque = {}

    while True:
        print(Back.BLUE + "\n===== CONTROLE DE ESTOQUE =====" + Style.RESET_ALL)
        print("1 - Adicionar novo produto")
        print("2 - Atualizar quantidade de um produto")
        print("3 - Listar todos os produtos")
        print("4 - Mostrar produtos com estoque zerado")
        print("5 - Voltar ao menu principal")

        opcao = (int(input("\nSelecione a opção desejada: ")))

        if opcao == 1:
            produto = (input("Nome do produto: "))
            quantidade = (int(input("Quantidade: ")))
            estoque[produto] = quantidade
            print(f"{produto} adicionado com {quantidade} unidades.")

        elif opcao == 2:
            produto = input("Produto a atualizar: ")
            if produto in estoque:
                nova_qtd = (int(input("Nova quantidade: ")))
                estoque[produto] = nova_qtd
                print(f"Quantidade de {produto} atualizada para {nova_qtd}.")
            else:
                print("Produto não encontrado.")

        elif opcao == 3:
            if estoque:
                print("\nLista de produtos:")
                for p, q in estoque.items():
                    print(f"- {p}: {q} unidades")
            else:
                print("Nenhum produto cadastrado.")

        elif opcao == 4:
            zerados = [p for p, q in estoque.items() if q == 0]
            if zerados:
                print("\nProdutos com estoque zerado:")
                for p in zerados:
                    print(f"- {p}")
            else:
                print("Nenhum produto com estoque zerado.")

        elif opcao == 5:
            break

        else:
            print("Opção inválida.\n")


menu_principal()
            