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

def retirar_livro():
    print("\n===== RETIRAR LIVRO =====")
    if not biblioteca:
        print("A biblioteca está vazia.")
        return

    titulo = input("Digite o título do livro a ser retirado: ").strip().lower()

    for livro in biblioteca:
        if titulo == livro["titulo"].lower() and livro["disponivel"]:
            livro["disponivel"] = False
            print(f"\nLivro '{livro['titulo']}' retirado com sucesso!")
            return

    print(f"\nLivro '{titulo}' não encontrado ou já emprestado.")

def consultar_livro():
    print("\n===== CONSULTAR LIVRO =====")
    if not biblioteca:
        print("A biblioteca está vazia.")
        return

    termo = input("Digite o título ou autor para buscar: ").strip().lower()
    encontrou = False

    for livro in biblioteca:
        if termo in livro["titulo"].lower() or termo in livro["autor"].lower():
            status = "Disponível" if livro["disponivel"] else "Emprestado"
            print(f"- {livro['titulo']} | Autor: {livro['autor']} ({livro['ano']}) [{status}]")
            encontrou = True

    if not encontrou:
        print("Nenhum livro encontrado com esse termo.")


def listar_livros():
    print("\n===== ACERVO DA BIBLIOTECA =====")
    if not biblioteca:
        print("Nenhum livro cadastrado no momento.")
        return

    contador = 1
    for livro in biblioteca:
        status = "Disponível" if livro["disponivel"] else "Emprestado"
        print(f"{contador}. {livro['titulo']} - {livro['autor']} ({livro['ano']}) [{status}]")
        contador += 1

def devolver_livro():
    print("\n===== DEVOLVER LIVRO =====")
    if not biblioteca:
        print("A biblioteca está vazia.")
        return

    titulo = input("Digite o título do livro a ser devolvido: ").strip().lower()

    for livro in biblioteca:
        if titulo == livro["titulo"].lower() and not livro["disponivel"]:
            livro["disponivel"] = True
            print(f"\nLivro '{livro['titulo']}' devolvido com sucesso!")
            return

    print(f"\nLivro '{titulo}' não encontrado ou já disponível.")

menu_principal()
