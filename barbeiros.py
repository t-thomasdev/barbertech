from conexao import conectar

def criar_barbeiro (nome):
    conn = conectar ()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO  tbl_barbeiros (nome_barbeiro) VALUES(%s)",
        (nome,)
    )
    conn.commit()
    conn.close()
    print(f"\n Barbeiro '{nome}' Cadastrado.")

def listar_barbeiros():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_barbeiro, nome_barbeiro FROM tbl_barbeiros")
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("Nenhum barbeiro encontrado. ")
        return
    for r in rows:
        print(f"[{r[0]}] {r[1]}")

def atualizar_barbeiro(id, nome):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tbl_barbeiros SET nome_barbeiro = %s WHERE id_barbeiro = %s",
        (nome, id)
    )
    conn.commit()
    conn.close()
    print(f"\nBarbeiro {id} atualizado.")

def deletar_barbeiro(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tbl_barbeiros WHERE id_barbeiro = %s", (id,))
    conn.commit()
    conn.close()
    print(f"\nBarbeiro {id} removido.")