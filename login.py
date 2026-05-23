from conexao import conectar

def cadastro():
    print("\n=== CADASTRO ====")
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    senha = input("Senha: ")

    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO tbl_usuarios (email_usuario, senha_usuario, tipo_usuario) VALUES (%s, %s, 'Cliente')",
            (email, senha)
        )
        id_usuario = cursor.lastrowid 

        cursor.execute(
            "INSERT INTO tbl_clientes (nome_cliente, telefone_cliente, email_cliente, usuario_cliente) VALUES (%s, %s, %s, %s)",
            (nome,telefone, email, id_usuario)
        )
        conn.commit()
        print(f"\nCadastro realizado com sucesso! Bem-vindo, {nome}!")
    except Exception as e:
        print(f"\nErro ao cadastrar: {e}")
    finally:
        conn.close()
        
def fazer_login():
    print("=== BARBERTECH ===")
    print("       Bem Vindo!         ")
    print("=========================")

    tentativas = 3

    while tentativas > 0:
        email = input("\nEmail: ")
        senha = input("Senha: ")

        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id_usuario, tipo_usuario FROM tbl_usuarios WHERE email_usuario=%s AND senha_usuario=%s",
            (email, senha)
        )
        usuario = cursor.fetchone()

        if usuario:                                         
            print(f"\nLogin realizado! Perfil: {usuario[1]}")

            cursor.execute(
                "SELECT id_cliente FROM tbl_clientes WHERE usuario_cliente = %s",
                (usuario[0],)
            )
            cliente = cursor.fetchone()
            id_cliente = cliente[0] if cliente else None

            conn.close()
            return {"id": usuario[0], "tipo": usuario[1], "id_cliente": id_cliente}

        else:
            tentativas -= 1
            print(f"mail ou senha incorretos. Tentativas restantes: {tentativas}")
            conn.close()

    print("\nMuitas tentativas. Encerrando...")
    return None

def tela_inicial():
    while True:
        print("\n===== BARBERTECH =====")
        print("1. Login")
        print("2. Cadastrar")
        print("0. Sair")
        op = input("Opção: ")

        if op ==  "1":
            return fazer_login()
        
        elif op == "2":
            cadastro()
        elif op == "0":
            print("Encerrando...")
            exit()


      