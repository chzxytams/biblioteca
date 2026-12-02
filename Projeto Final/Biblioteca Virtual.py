#Menu
def menu_principal():
    while True:
        print("\n===== BIBLIOTECA VIRTUAL =====")
        print("1 - Adicionar livro")
        print("2 - Retirar livro")
        print("3 - Consultar livro")
        print("4 - Listar livros")
        print("5 - Devolver livro")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_livro()
        elif opcao == "2":
            retirar_livro()
        elif opcao == "3":
            consultar_livro()
        elif opcao == "4":
            listar_livros()
        elif opcao == "5":
            devolver_livro()
        elif opcao == "0":
            print("Encerrando a biblioteca. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")


#Armazenará os livros
biblioteca = []

def adicionar_livro():
    print("\n===== ADICIONAR LIVRO =====")

    titulo = input("Digite o título do livro: ")
    autor = input("Digite o nome do autor: ")
    ano = input("Digite o ano de publicação: ")

    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "disponivel": True
    }

    biblioteca.append(livro)

    print("\nLivro cadastrado com sucesso!")
