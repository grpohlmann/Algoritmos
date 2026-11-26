print("-" * 26)
print("|  .: Menu de Sistema :.  |")
print("-" * 26)

while (True):
    print("\nMenu")
    print("1 - Cadastrar")
    print("2 - Editar")
    print("3 - Deletar")
    print("4 - Exibir")
    print("0 - Sair")

    try:
        opcao_menu = int(input("Digite a opção desejada: "))
    except ValueError:
        print("ERRO: Valor inválido! Insira uma opção válida.")
        continue

    if opcao_menu > 4 or opcao_menu < 0:
        print("Opção inválida! Seleciona uma opção válida.")

    match opcao_menu:
        case 1:
            print("-" * 26)
            print("| .: Cadastro de Usuário :. |")
            print("-" * 26)
        case 2:
            print("-" * 26)
            print("| .: Iniciar Edição :. |")
            print("-" * 26)
        case 3:
            print("-" * 26)
            print("| .: Deletar Usuário Cadastrado :. |")
            print("-" * 26)
        case 4:
            print("-" * 26)
            print("| .: Exibir Usuário Cadastrado :. |")
            print("-" * 26)

    if opcao_menu != 0:
        continue
    else:
        print("\nSessão Encerrada.")
        break