def criar():
    try:
        with open("lista_arquivos/notas.txt", "x"):
            print("Arquivo criado!")
    except:
        res = input("Arquivo já está criado! Deseja criar um novo (todos os dados serão perdidos)? (s/n): ")
        if res.lower() == "s":
            with open("lista_arquivos/notas.txt", "w+"):
                print("Arquivo novo criado!")

def main():
    while True:
        print("1. Criar")
        print("2. Incluir")
        print("3. Sair")
        op = int(input("Digite a opção desejada: "))
        if op == 1:
            criar()
        elif op == 2:
            pass
        elif op == 3:
            break
        else:
            print("Opção inválida!")
main()