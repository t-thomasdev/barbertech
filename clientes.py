from conexao import conectar

def criar_cliente (nome, telefone, email):
    conn = conectar()
    cursor = conn.cursor ()
    cursor.execute (
        "INSERT INTO tbl_clientes (nome_cliente, telefone_cliente, email_cliente) VALUES (%s, %s, %s)",
        (nome, telefone, email)
    )
    conn.commit()
    conn.close()
    print(f"\nCliente '{nome}' cadastrado.")

def listar_cliente ():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute ("SELECT id_cliente, nome_cliente, telefone_cliente, email_cliente FROM tbl_clientes")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        print("Nenhum cliente encontrado.")
        return
    for r in rows:
        print(f"[{r[0]}] {r[1]} | Tel: {r[2]} | Email: {r[3]}")

def atualizar_cliente(id, nome, telefone, email):
    conn=conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tbl_clientes SET nome_cliente = %s, telefone_cliente = %s, email_cliente = %s WHERE id_cliente = %s",
        (nome, telefone, email, id)
    )
    
    conn.commit()
    conn.close()
    print(f"\nCliente {id} atualizado.")

def deletar_cliente(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tbl_clientes WHERE id_cliente = %s", (id,))
    conn.commit()
    conn.close()
    print(f"\n  Cliente {id} removido.")

    





