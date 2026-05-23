from conexao import conectar

HORARIOS = [
    "08:00", "09:00", "10:00", "11:00",
    "13:00", "14:00", "15:00", "16:00", "17:00"
]

def horarios_disponiveis(id_barbeiro, data):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT hora_agendamento FROM tbl_agendamentos  WHERE barbeiro_agendamento = %s AND data_agendamento = %s",
        (id_barbeiro, data)
    )
    ocupados = [str(r[0]) [: 5] for r in cursor.fetchall()]
    conn.close()
    
    return [h for h in HORARIOS if  h not in ocupados]

def criar_agendamento(id_cliente, id_barbeiro, id_servico, data):
    disponiveis = horarios_disponiveis(id_barbeiro, data)

    if not disponiveis:
        print("Nenhum horário disponível para este barbeiro nesta data.")
        return
    
    print("\n Horários disponíveis: ")
    for i, h in enumerate(disponiveis):
        print(f"{i + 1} . {h} ")

    op = int(input("Escolha o horário: ")) - 1
    if op < 0 or op >= len(disponiveis):
        print("Opção Inválida.")
        return
    
    hora = disponiveis[op]

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO tbl_agendamentos 
           (cliente_agendamento, barbeiro_agendamento, servico_agendamento, data_agendamento, hora_agendamento)
           VALUES (%s, %s, %s, %s, %s)""",
        (id_cliente, id_barbeiro, id_servico, data, hora)
    )

    conn.commit()
    conn.close()
    print(f"\n✅ Agendamento criado para {data} às {hora}.")

def listar_agendamentos ():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
            SELECT a.id_agendamento, c.nome_cliente, b.nome_barbeiro, s.nome_servico,
                   a.data_agendamento, a.hora_agendamento, a.status_agendamento
                   FROM tbl_agendamentos a
                   JOIN tbl_clientes c ON a.cliente_agendamento = c.id_cliente
                   JOIN tbl_barbeiros b ON a.barbeiro_agendamento = b.id_barbeiro
                   JOIN tbl_servicos s ON a.servico_agendamento = s.id_servico
                   ORDER BY a.data_agendamento, a.hora_agendamento
""")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        print("Nenhum agendamento encontrado.")
        return
    for r in rows:
        print(f"[{r[0]}] {r[4]} às {r[5]} | Cliente: {r[1]} | Barbeiro: {r[2]} | Serviço: {r[3]} | Status: {r[6]}")

def atualizar_status(id, status):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tbl_agendamentos SET status_agendamento = %s WHERE id_agendamento = %s",
        (status, id)
    )
    conn.commit()
    conn.close()
    print(f"\nStatus do agendamento {id} atualizado para '{status}'.")

def deletar_agendamento(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tbl_agendamentos WHERE id_agendamento = %s", (id,))
    conn.commit()
    conn.close()
    print(f"\nAgendamento {id} removido.")

