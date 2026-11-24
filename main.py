"""
Menu Interativo do Sistema de Clínica Veterinária.
"""

from datetime import datetime

from clinicavet import SistemaClinica


def limpar_tela():
    """Limpa a tela (funciona em Windows e Linux/Mac)."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    """Pausa para o usuário ver a mensagem."""
    input("\nPressione Enter para continuar...")


def perguntar_sim_nao(texto):
    return input(f"{texto} (s/n): ").strip().lower() == 's'


def menu_tutores(sistema):
    """Menu de tutores e animais."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("MENU DE TUTORES E ANIMAIS")
        print("=" * 60)
        print("1. Cadastrar tutor")
        print("2. Cadastrar animal")
        print("3. Buscar tutor por CPF")
        print("4. Buscar animal por nome + CPF do tutor")
        print("5. Remover tutor")
        print("6. Remover animal")
        print("7. Relatório de tutores e animais")
        print("0. Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do tutor: ")
            cpf = input("CPF: ")
            telefone = input("Telefone: ")
            sucesso, msg = sistema.cadastrar_tutor(nome, cpf, telefone)
            print(f"\n{msg}")
            pausar()

        elif opcao == "2":
            cpf = input("CPF do tutor: ")
            nome = input("Nome do animal: ")
            especie = input("Espécie: ")
            raca = input("Raça: ")
            idade = int(input("Idade (anos): "))
            sucesso, msg = sistema.cadastrar_animal(cpf, nome, especie, raca, idade)
            print(f"\n{msg}")
            pausar()

        elif opcao == "3":
            cpf = input("CPF do tutor: ")
            tutor = sistema.buscar_tutor(cpf)
            if tutor:
                print(f"\nTutor encontrado: {tutor}")
                print(f"Animais: {len(tutor.listar_animais())}")
                for animal in tutor.listar_animais():
                    print(f"  - {animal}")
            else:
                print("\nTutor não encontrado")
            pausar()

        elif opcao == "4":
            nome = input("Nome do animal: ")
            cpf = input("CPF do tutor: ")
            animal, tutor = sistema.buscar_animal(nome, cpf)
            if animal:
                print(f"\nAnimal: {animal}")
                print(f"Tutor: {tutor}")
            else:
                print("\nAnimal não encontrado para este tutor")
            pausar()

        elif opcao == "5":
            cpf = input("CPF do tutor a remover: ")
            sucesso, msg = sistema.remover_tutor(cpf)
            print(f"\n{msg}")
            pausar()

        elif opcao == "6":
            cpf = input("CPF do tutor: ")
            nome = input("Nome do animal a remover: ")
            sucesso, msg = sistema.remover_animal(cpf, nome)
            print(f"\n{msg}")
            pausar()

        elif opcao == "7":
            print("\n" + sistema.gerenciador_tutores.relatorio_completo())
            pausar()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida!")
            pausar()


def menu_estoque(sistema):
    """Menu de estoque."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("MENU DE ESTOQUE")
        print("=" * 60)
        print("1. Cadastrar produto")
        print("2. Adicionar lote")
        print("3. Baixar estoque")
        print("4. Verificar alertas")
        print("5. Ajustar inventário")
        print("6. Limpar lotes vencidos")
        print("7. Relatório de estoque")
        print("8. Relatório de perdas")
        print("0. Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            codigo = input("Código: ")
            nome = input("Nome: ")
            fornecedor = input("Fornecedor: ")
            preco_compra = float(input("Preço de compra: "))
            preco_venda = float(input("Preço de venda: "))
            estoque_minimo = int(input("Estoque mínimo: "))
            sucesso, msg = sistema.cadastrar_produto(codigo, nome, fornecedor, preco_compra, preco_venda, estoque_minimo)
            print(f"\n{msg}")
            pausar()

        elif opcao == "2":
            codigo = input("Código do produto: ")
            codigo_lote = input("Código do lote: ")
            quantidade = int(input("Quantidade: "))
            preco_compra = float(input("Preço de compra do lote: "))
            print("Data de compra (deixe vazio para hoje):")
            data_compra_str = input("Data (DD/MM/AAAA): ")
            if data_compra_str:
                data_compra = datetime.strptime(data_compra_str, "%d/%m/%Y")
            else:
                data_compra = datetime.now()
            print("Data de validade (deixe vazio se não tiver):")
            data_validade_str = input("Data (DD/MM/AAAA): ")
            data_validade = datetime.strptime(data_validade_str, "%d/%m/%Y") if data_validade_str else None
            sucesso, msg = sistema.adicionar_lote(codigo, codigo_lote, data_compra, data_validade, quantidade, preco_compra)
            print(f"\n{msg}")
            pausar()

        elif opcao == "3":
            codigo = input("Código do produto: ")
            quantidade = int(input("Quantidade a baixar: "))
            sucesso, msg = sistema.baixar_estoque(codigo, quantidade)
            print(f"\n{msg}")
            pausar()

        elif opcao == "4":
            alertas = sistema.gerenciador_estoque.verificar_alertas()
            if alertas:
                print("\nProdutos com estoque baixo:")
                for produto in alertas:
                    print(f"  - {produto.nome}: {produto.quantidade_total()} (mínimo: {produto.estoque_minimo})")
            else:
                print("\nNenhum produto com estoque baixo")
            pausar()

        elif opcao == "5":
            codigo = input("Código do produto: ")
            nova_quantidade = int(input("Nova quantidade em estoque: "))
            sucesso, msg = sistema.ajustar_inventario(codigo, nova_quantidade)
            print(f"\n{msg}")
            pausar()

        elif opcao == "6":
            perdas = sistema.limpar_lotes_vencidos()
            print(f"\n{len(perdas)} lote(s) vencido(s) removido(s).")
            print("\n" + sistema.gerenciador_estoque.relatorio_perdas())
            pausar()

        elif opcao == "7":
            print("\n" + sistema.gerenciador_estoque.relatorio_estoque())
            pausar()

        elif opcao == "8":
            print("\n" + sistema.gerenciador_estoque.relatorio_perdas())
            pausar()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida!")
            pausar()


def menu_atendimento(sistema):
    """Menu de atendimento."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("MENU DE ATENDIMENTO")
        print("=" * 60)
        print("1. Adicionar animal à fila")
        print("2. Chamar próximo animal (consultório livre)")
        print("3. Remover animal da fila")
        print("4. Relatório da fila")
        print("0. Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome_animal = input("Nome do animal: ")
            nome_tutor = input("Nome do tutor: ")
            queixa = input("Queixa: ")
            emergencia = perguntar_sim_nao("É emergência?")
            sucesso, msg = sistema.adicionar_animal_fila(nome_animal, nome_tutor, queixa, emergencia)
            print(f"\n{msg}")
            pausar()

        elif opcao == "2":
            sucesso, proximo = sistema.consultorio_liberado()
            if proximo:
                print(f"\nPróximo animal: {proximo.nome_animal} - Tutor: {proximo.nome_tutor}")
                print(f"Queixa: {proximo.queixa}")
                print(f"Emergência: {'Sim' if proximo.emergencia else 'Não'}")
            else:
                print("\nNenhum animal aguardando")
            pausar()

        elif opcao == "3":
            nome_animal = input("Nome do animal a remover: ")
            sucesso, msg = sistema.gerenciador_atendimento.remover_por_nome_animal(nome_animal)
            print(f"\n{msg}")
            pausar()

        elif opcao == "4":
            print("\n" + sistema.gerenciador_atendimento.relatorio_atendimento())
            pausar()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida!")
            pausar()


def menu_diagnostico(sistema):
    """Menu de diagnóstico (árvore de sistemas)."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("MENU DE DIAGNÓSTICO")
        print("=" * 60)
        print("1. Exibir árvore de sistemas")
        print("2. Marcar estrutura como alterada")
        print("3. Marcar estrutura como saudável")
        print("4. Relatório de diagnóstico")
        print("0. Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\n" + sistema.exibir_arvore_sistemas())
            pausar()

        elif opcao == "2":
            nome = input("Nome da estrutura: ")
            sucesso, msg = sistema.marcar_alterado(nome)
            print(f"\n{msg}")
            pausar()

        elif opcao == "3":
            nome = input("Nome da estrutura: ")
            sucesso, msg = sistema.marcar_saudavel(nome)
            print(f"\n{msg}")
            pausar()

        elif opcao == "4":
            print("\n" + sistema.relatorio_diagnostico())
            pausar()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida!")
            pausar()


def menu_prontuario(sistema):
    """Menu de prontuário."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("MENU DE PRONTUÁRIO")
        print("=" * 60)
        print("1. Abrir prontuário")
        print("2. Adicionar medicamento")
        print("3. Adicionar procedimento")
        print("4. Remover item")
        print("5. Dar alta")
        print("6. Fechar prontuário e registrar pagamento")
        print("7. Relatório do prontuário")
        print("8. Relatório geral de prontuários")
        print("0. Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome_animal = input("Nome do animal: ")
            nome_tutor = input("Nome do tutor: ")
            veterinario = input("Veterinário: ")
            sucesso, prontuario = sistema.abrir_prontuario(nome_animal, nome_tutor, veterinario)
            print(f"\nProntuário aberto: #{prontuario.numero}")
            pausar()

        elif opcao == "2":
            numero = int(input("Número do prontuário: "))
            codigo = input("Código do medicamento: ")
            descricao = input("Descrição: ")
            valor = float(input("Valor unitário: "))
            quantidade = int(input("Quantidade: "))
            sucesso, msg = sistema.adicionar_medicamento_prontuario(numero, codigo, descricao, valor, quantidade)
            print(f"\n{msg}")
            pausar()

        elif opcao == "3":
            numero = int(input("Número do prontuário: "))
            codigo = input("Código do procedimento: ")
            descricao = input("Descrição: ")
            valor = float(input("Valor: "))
            sucesso, msg = sistema.adicionar_procedimento_prontuario(numero, codigo, descricao, valor)
            print(f"\n{msg}")
            pausar()

        elif opcao == "4":
            numero = int(input("Número do prontuário: "))
            codigo = input("Código do item a remover: ")
            sucesso, msg = sistema.remover_item_prontuario(numero, codigo)
            print(f"\n{msg}")
            pausar()

        elif opcao == "5":
            numero = int(input("Número do prontuário: "))
            sucesso, msg = sistema.dar_alta_prontuario(numero)
            print(f"\n{msg}")
            pausar()

        elif opcao == "6":
            numero = int(input("Número do prontuário: "))
            nome_pagador = input("Nome de quem pagou: ")
            print("Formas: PIX, cartao, dinheiro")
            forma = input("Forma de pagamento: ")
            if forma.strip().lower() == "cartao":
                num_parcelas = int(input("Número de parcelas: "))
            else:
                num_parcelas = 1
            sucesso, log = sistema.concluir_atendimento(numero, nome_pagador, forma, num_parcelas)
            print(f"\n{log}")
            pausar()

        elif opcao == "7":
            numero = int(input("Número do prontuário: "))
            print("\n" + sistema.gerenciador_prontuarios.relatorio_prontuario(numero))
            pausar()

        elif opcao == "8":
            print("\n" + sistema.gerenciador_prontuarios.relatorio_geral())
            pausar()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida!")
            pausar()


def menu_pagamento(sistema):
    """Menu de pagamento e consumo."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("MENU DE PAGAMENTO E CONSUMO")
        print("=" * 60)
        print("1. Relatório de pagamento por prontuário")
        print("2. Relatório geral de pagamentos")
        print("3. Relatório de consumo de medicamentos")
        print("0. Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            numero = int(input("Número do prontuário: "))
            print("\n" + sistema.gerenciador_pagamento.relatorio_pagamento(numero))
            pausar()

        elif opcao == "2":
            print("\n" + sistema.gerenciador_pagamento.relatorio_geral())
            pausar()

        elif opcao == "3":
            print("\n" + sistema.relatorio_consumo())
            pausar()

        elif opcao == "0":
            break

        else:
            print("\nOpção inválida!")
            pausar()


def menu_principal():
    """Menu principal do sistema."""
    sistema = SistemaClinica(num_consultorios=3)

    while True:
        limpar_tela()
        print("=" * 60)
        print("SISTEMA DE CLÍNICA VETERINÁRIA")
        print("=" * 60)
        print("1. Tutores e Animais")
        print("2. Estoque")
        print("3. Atendimento")
        print("4. Diagnóstico")
        print("5. Prontuário")
        print("6. Pagamento e Consumo")
        print("7. Relatório Geral do Sistema")
        print("8. Simular Atendimento Completo")
        print("0. Sair")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_tutores(sistema)
        elif opcao == "2":
            menu_estoque(sistema)
        elif opcao == "3":
            menu_atendimento(sistema)
        elif opcao == "4":
            menu_diagnostico(sistema)
        elif opcao == "5":
            menu_prontuario(sistema)
        elif opcao == "6":
            menu_pagamento(sistema)
        elif opcao == "7":
            print("\n" + sistema.relatorio_geral())
            pausar()
        elif opcao == "8":
            print("\n=== SIMULAÇÃO DE ATENDIMENTO COMPLETO ===")
            print("Dica: a simulação usa Amoxicilina (MED-AMOX) e Consulta; cadastre no estoque para a baixa funcionar.")
            nome_animal = input("Nome do animal: ")
            nome_tutor = input("Nome do tutor: ")
            queixa = input("Queixa: ")
            veterinario = input("Veterinário: ")
            print("Formas: PIX, cartao, dinheiro")
            forma_pagamento = input("Forma de pagamento: ")
            nome_pagador = input("Nome de quem pagou: ")
            if forma_pagamento.strip().lower() == "cartao":
                num_parcelas = int(input("Número de parcelas: "))
            else:
                num_parcelas = 1
            emergencia = perguntar_sim_nao("É emergência?")

            sucesso, log = sistema.atendimento_completo(
                nome_animal, nome_tutor, queixa, veterinario,
                forma_pagamento, nome_pagador, num_parcelas, emergencia
            )
            print("\n" + log)
            pausar()
        elif opcao == "0":
            print("\nSaindo do sistema...")
            break
        else:
            print("\nOpção inválida!")
            pausar()


if __name__ == "__main__":
    menu_principal()
