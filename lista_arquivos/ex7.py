import csv

caminho_arquivo = "lista_arquivos/produtos.csv"
fieldnames = ["codigo", "descricao", "preco"]
produtos = []

def carregar_produtos():
    global produtos
    produtos = []
    try:
        with open(caminho_arquivo, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for produto in reader:
                produtos.append(produto)
    except FileNotFoundError:
        salvar_produtos()

def salvar_produtos():
    with open(caminho_arquivo, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(produtos)

def ler_produtos():
    print("Produtos cadastrados:")
    for produto in produtos:
        print(f"Código: {produto["codigo"]} | Descrição: {produto["descricao"]} | Preço: {produto["preco"]}")

def criar_produto():
    cod = input("Digite o código do produto: ")
    desc = input("Digite a descrição do produto: ")
    preco = float(input("Digite o preço do produto: "))
    existe = False

    for produto in produtos:
        if produto["codigo"] == cod:
            existe = True
            break

    if existe:
        print("Já existe um produto com este código!")
        return

    produtos.append({"codigo": cod, "descricao": desc, "preco": preco})
    salvar_produtos()
    print("Produto criado!")

def atualizar_produto():
    print("Atualizar produto")
    for i in range(len(produtos)):
        print(f"{i} - Código: {produtos[i]["codigo"]} | Descrição: {produtos[i]["descricao"]} | Preço: {produtos[i]["preco"]}")
    op = int(input("Digite a opção do produto a ser alterado: "))
    if op >= 0 and op < len(produtos):
        cod = input("Digite o código do produto: ")
        desc = input("Digite a descrição do produto: ")
        preco = float(input("Digite o preço do produto: "))
        produtos[op] = {"codigo": cod, "descricao": desc, "preco": preco}
        salvar_produtos()
        print("Produto alterado!")
    else:
        print("Opção inválida!")

def deletar_produto():
    print("Deletar produto")
    for i in range(len(produtos)):
        print(f"{i} - Código: {produtos[i]["codigo"]} | Descrição: {produtos[i]["descricao"]} | Preço: {produtos[i]["preco"]}")
    op = int(input("Digite a opção do produto a ser deletado: "))
    if op >= 0 and op < len(produtos):
        del produtos[op]
        salvar_produtos()
        print("Produto deletado!")
    else:
        print("Opção inválida!")

def main():
    carregar_produtos()
    while True:
        print("CRUD de produtos")
        print("1 - Ler produtos")
        print("2 - Criar produto")
        print("3 - Atualizar produto")
        print("4 - Deletar produto")
        print("5 - Sair")
        op = int(input("Digite a opção desejada: "))
        if op == 1:
            ler_produtos()
        elif op == 2:
            criar_produto()
        elif op == 3:
            atualizar_produto()
        elif op == 4:
            deletar_produto()
        elif op == 5:
            break
        else:
            print("Opção inválida!")
main()