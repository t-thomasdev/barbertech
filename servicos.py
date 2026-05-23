from conexao import conectar

def criar_servico(nome, preco, duracao):
    conn = conectar ()
    cursor = conn.cursor()
    cursor.execute (
        "INSERT INTO tbl_servicos (nome_servico, preco_servico, duracao_minutos) VALUES (%s, %s, %s)",
        (nome, preco, duracao)
    )
    conn.commit()
    conn.close()
    print(f"\nServiço '{nome}' cadastrado.")

def listar_servicos ():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_servico, nome_servico, preco_servico, duracao_minutos FROM tbl_servicos")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        print("Nenhum serviço encontrado.")
        return
    for r in rows:
        print(f"[{r[0]}] {r[1]} | R$ {r[2]} | {r[3]} min")

def atualizar_servico (id, nome, preco, duracao):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tbl_servicos SET nome_servico = %s, preco_servico = %s, duracao_minutos = %s WHERE id_servico = %s",
        (nome, preco, duracao, id)
    )
    conn.commit()
    conn.close()
    print(f"Serviço {id} atualizado.")

def deletar_servico (id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tbl_servicos WHERE id_servico = %s", (id,))
    conn.commit()
    conn.close()
    print(f"\nServiço {id} deletado com sucesso. ")