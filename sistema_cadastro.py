usuarios = []

def cadastrar_usuario():
    print("\n=== Cadastro de Usuário ===")
    nome = input("Nome: ")
    idade = input("Idade: ")
    email = input("Email: ")

    usuario = {
        "nome": nome,
        "idade": idade,
        "email": email
    }

    usuarios.append(usuario)
    print("✅ Usuário cadastrado com sucesso!")

def listar_usuarios():
    print("\n=== Lista de Usuários ===")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    else:
        for i, usuario in enumerate(usuarios, start=1):
            print(f"\nUsuário {i}")
            print(f"Nome: {usuario['nome']}")
            print(f"Idade: {usuario['idade']}")
            print(f"Email: {usuario['email']}")

def menu():
    while True:
        print("\n=== Sistema de Cadastro ===")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Sair")
