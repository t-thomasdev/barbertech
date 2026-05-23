from login import tela_inicial
from clientes import criar_cliente, listar_cliente, atualizar_cliente, deletar_cliente
from barbeiros import criar_barbeiro, listar_barbeiros, atualizar_barbeiro, deletar_barbeiro
from servicos import criar_servico, listar_servicos, atualizar_servico, deletar_servico
from agendamento import criar_agendamento, listar_agendamentos, atualizar_status, deletar_agendamento

usuario = tela_inicial()

if usuario is None:
    exit()

while True:

    # ═══════════════ ADMIN ═══════════════
    if usuario["tipo"] == "Admin":
        print("\n==== BARBERTECH ====")
        print("1. Clientes")
        print("2. Barbeiros")
        print("3. Serviços")
        print("4. Agendamentos")
        print("0. Sair")
        op = input("Opção: ")

        if op == "1":
            print("\n1. Listar  2. Criar  3. Atualizar  4. Deletar  0. Voltar")
            sub = input("Opção: ")
            if sub == "1":
                listar_cliente()
            elif sub == "2":
                n = input("Nome: ")
                t = input("Telefone: ")
                e = input("Email: ")
                criar_cliente(n, t, e)
            elif sub == "3":
                listar_cliente()
                id = int(input("ID: "))
                n = input("Nome: ")
                t = input("Telefone: ")
                e = input("Email: ")
                atualizar_cliente(id, n, t, e)
            elif sub == "4":
                listar_cliente()
                deletar_cliente(int(input("ID: ")))

        elif op == "2":
            print("\n1. Listar  2. Criar  3. Atualizar  4. Deletar  0. Voltar")
            sub = input("Opção: ")
            if sub == "1":
                listar_barbeiros()
            elif sub == "2":
                criar_barbeiro(input("Nome: "))
            elif sub == "3":
                listar_barbeiros()
                id = int(input("ID: "))
                atualizar_barbeiro(id, input("Nome: "))
            elif sub == "4":
                listar_barbeiros()
                deletar_barbeiro(int(input("ID: ")))

        elif op == "3":
            print("\n1. Listar  2. Criar  3. Atualizar  4. Deletar  0. Voltar")
            sub = input("Opção: ")
            if sub == "1":
                listar_servicos()
            elif sub == "2":
                n = input("Nome: ")
                p = float(input("Preço: "))
                d = int(input("Duração (min): "))
                criar_servico(n, p, d)
            elif sub == "3":
                listar_servicos()
                id = int(input("ID: "))
                n = input("Nome: ")
                p = float(input("Preço: "))
                d = int(input("Duração (min): "))
                atualizar_servico(id, n, p, d)
            elif sub == "4":
                listar_servicos()
                deletar_servico(int(input("ID: ")))

        elif op == "4":
            print("\n1. Listar  2. Novo  3. Atualizar Status  4. Cancelar  0. Voltar")
            sub = input("Opção: ")
            if sub == "1":
                listar_agendamentos()
            elif sub == "2":
                listar_barbeiros(); b = int(input("ID Barbeiro: "))
                listar_servicos();  s = int(input("ID Serviço: "))
                d = input("Data (AAAA-MM-DD): ")
                criar_agendamento(usuario["id_cliente"], b, s, d)
            elif sub == "3":
                listar_agendamentos()
                id = int(input("ID Agendamento: "))
                print("Pendente / Confirmado / Concluído / Cancelado")
                atualizar_status(id, input("Novo status: "))
            elif sub == "4":
                listar_agendamentos()
                deletar_agendamento(int(input("ID: ")))

        elif op == "0":
            print("\nEncerrando... Até logo!")
            break

    # ═══════════════ CLIENTE ═══════════════
    elif usuario["tipo"] == "Cliente":
        print("\n===== BARBERTECH =====")
        print("Olá, Cliente!")
        print("1. Fazer Agendamento")
        print("2. Meus Agendamentos")
        print("0. Sair")
        op = input("Opção: ")

        if op == "1":
            listar_barbeiros(); b = int(input("ID Barbeiro: "))
            listar_servicos();  s = int(input("ID Serviço: "))
            d = input("Data (AAAA-MM-DD): ")
            criar_agendamento(usuario["id_cliente"], b, s, d)
        elif op == "2":
            listar_agendamentos()
        elif op == "0":
            print("\nEncerrando... Até logo!")
            break
