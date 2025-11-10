usuarios = {} 

def cadastrar_usuario():
    print("\n=== Cadastro de Novo Usuário ===")
    usuario = input("Digite o nome de usuário: ")
    
    if usuario in usuarios:
        print("⚠️ Usuário já cadastrado! Tente outro nome.")
        return
    3
    senha = input("Digite a senha: ")
    usuarios[usuario] = senha
    print("✅ Cadastro realizado com sucesso!")

def fazer_login():
    print("\n=== Login de Usuário ===")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    
    if usuario in usuarios and usuarios[usuario] == senha:
        print(f"🔓 Login bem-sucedido! Bem-vindo(a), {usuario}!")
    else:
        print("❌ Usuário ou senha incorretos!")

def exibir_usuarios():
    print("\n=== Lista de Usuários Cadastrados ===")
    if usuarios:
        for nome in usuarios.keys():
            print(f"- {nome}")
    else:
        print("Nenhum usuário cadastrado ainda.")


while True:
    print("\n=== MENU ===")
    print("1 - Cadastrar novo usuário")
    print("2 - Fazer login")
    print("3 - Mostrar usuários cadastrados")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_usuario()
    elif opcao == "2":
        fazer_login()
    elif opcao == "3":
        exibir_usuarios()
    elif opcao == "4":
        print("👋 Encerrando o sistema. Até mais!")
        break
    else:
        print("❌ Opção inválida! Tente novamente.")
