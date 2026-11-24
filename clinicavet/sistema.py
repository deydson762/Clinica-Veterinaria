"""
Sistema da Clínica Veterinária - Integração de todos os módulos.

Coordena o fluxo completo de atendimento: fila, diagnóstico, prontuário,
baixa de estoque, alta, fechamento e pagamento.
"""

from datetime import datetime

from .tutores import GerenciadorTutores
from .estoque import GerenciadorEstoque
from .atendimento import GerenciadorAtendimento
from .diagnostico import ArvoreSistemas
from .prontuario import GerenciadorProntuarios
from .pagamento import GerenciadorPagamento


class SistemaClinica:
    """
    Sistema integrado da clínica veterinária.
    Combina todos os gerenciadores em um único sistema.
    """
    def __init__(self, num_consultorios=3):
        self.gerenciador_tutores = GerenciadorTutores()
        self.gerenciador_estoque = GerenciadorEstoque()
        self.gerenciador_atendimento = GerenciadorAtendimento(num_consultorios=num_consultorios)
        self.arvore_sistemas = ArvoreSistemas()
        self.gerenciador_prontuarios = GerenciadorProntuarios()
        self.gerenciador_pagamento = GerenciadorPagamento()
        self.consumos = []  # Registro do que cada tutor/animal consumiu

    # ===== TUTORES E ANIMAIS =====
    def cadastrar_tutor(self, nome, cpf, telefone):
        return self.gerenciador_tutores.cadastrar_tutor(nome, cpf, telefone)

    def cadastrar_animal(self, cpf_tutor, nome, especie, raca, idade):
        return self.gerenciador_tutores.cadastrar_animal(cpf_tutor, nome, especie, raca, idade)

    def buscar_tutor(self, cpf):
        return self.gerenciador_tutores.buscar_tutor(cpf)

    def buscar_animal(self, nome_animal, cpf_tutor):
        return self.gerenciador_tutores.buscar_animal(nome_animal, cpf_tutor)

    def remover_tutor(self, cpf):
        return self.gerenciador_tutores.remover_tutor(cpf)

    def remover_animal(self, cpf_tutor, nome_animal):
        return self.gerenciador_tutores.remover_animal(cpf_tutor, nome_animal)

    # ===== ESTOQUE =====
    def cadastrar_produto(self, codigo, nome, fornecedor, preco_compra, preco_venda, estoque_minimo=10):
        return self.gerenciador_estoque.cadastrar_produto(codigo, nome, fornecedor, preco_compra, preco_venda, estoque_minimo)

    def adicionar_lote(self, codigo_produto, codigo_lote, data_compra, data_validade, quantidade, preco_compra):
        return self.gerenciador_estoque.adicionar_lote(codigo_produto, codigo_lote, data_compra, data_validade, quantidade, preco_compra)

    def baixar_estoque(self, codigo_produto, quantidade):
        return self.gerenciador_estoque.baixar_estoque(codigo_produto, quantidade)

    def ajustar_inventario(self, codigo_produto, nova_quantidade):
        return self.gerenciador_estoque.ajustar_inventario(codigo_produto, nova_quantidade)

    def limpar_lotes_vencidos(self):
        return self.gerenciador_estoque.limpar_lotes_vencidos()

    # ===== ATENDIMENTO =====
    def adicionar_animal_fila(self, nome_animal, nome_tutor, queixa, emergencia=False):
        return self.gerenciador_atendimento.adicionar_animal(nome_animal, nome_tutor, queixa, emergencia)

    def proximo_animal(self):
        return self.gerenciador_atendimento.proximo_animal()

    def consultorio_liberado(self):
        return self.gerenciador_atendimento.consultorio_liberado()

    # ===== DIAGNÓSTICO =====
    def exibir_arvore_sistemas(self):
        return self.arvore_sistemas.exibir_arvore()

    def marcar_alterado(self, nome_estrutura):
        return self.arvore_sistemas.marcar_alterado(nome_estrutura)

    def marcar_saudavel(self, nome_estrutura):
        return self.arvore_sistemas.marcar_saudavel(nome_estrutura)

    def listar_alterados(self):
        return self.arvore_sistemas.listar_alterados()

    def relatorio_diagnostico(self):
        return self.arvore_sistemas.relatorio_diagnostico()

    # ===== PRONTUÁRIO =====
    def abrir_prontuario(self, nome_animal, nome_tutor, veterinario):
        return self.gerenciador_prontuarios.abrir_prontuario(nome_animal, nome_tutor, veterinario)

    def adicionar_medicamento_prontuario(self, numero, codigo, descricao, valor, quantidade=1):
        return self.gerenciador_prontuarios.adicionar_item_prontuario(numero, codigo, descricao, valor, "medicamento", quantidade)

    def adicionar_procedimento_prontuario(self, numero, codigo, descricao, valor):
        return self.gerenciador_prontuarios.adicionar_item_prontuario(numero, codigo, descricao, valor, "procedimento", 1)

    def remover_item_prontuario(self, numero, codigo):
        return self.gerenciador_prontuarios.remover_item_prontuario(numero, codigo)

    def dar_alta_prontuario(self, numero):
        return self.gerenciador_prontuarios.dar_alta_prontuario(numero)

    def buscar_prontuario(self, numero):
        return self.gerenciador_prontuarios.buscar_prontuario(numero)

    # ===== PAGAMENTO E CONSUMO =====
    @staticmethod
    def _normalizar_forma_pagamento(forma_pagamento):
        forma = (forma_pagamento or "").strip().lower()
        if forma == "pix":
            return "PIX"
        if forma in ("cartao", "cartão", "credito", "crédito", "card"):
            return "cartao"
        if forma == "dinheiro":
            return "dinheiro"
        return forma_pagamento

    def concluir_atendimento(self, numero_prontuario, nome_pagador, forma_pagamento="dinheiro", num_parcelas=1):
        """
        Fecha o prontuário: dá baixa no estoque dos medicamentos,
        fecha o prontuário e registra o pagamento.
        Retorna (sucesso, log).
        """
        log = []
        log.append("=== FECHAMENTO DO PRONTUÁRIO ===")

        prontuario = self.buscar_prontuario(numero_prontuario)
        if prontuario is None:
            return False, "Prontuário não encontrado"

        if not prontuario.alta_concedida:
            return False, "Animal ainda não recebeu alta. Não é possível fechar o prontuário."

        forma_norm = self._normalizar_forma_pagamento(forma_pagamento)
        if forma_norm not in ("PIX", "cartao", "dinheiro"):
            return False, "Forma de pagamento inválida"

        # Baixa de estoque dos medicamentos (FIFO) e registro de consumo
        log.append("1. Baixa de estoque dos medicamentos:")
        consumos_prontuario = []
        for item in prontuario.listar_itens():
            if item.tipo != "medicamento":
                continue
            quantidade = item.quantidade or 1
            sucesso, msg, consumos = self.gerenciador_estoque.baixar_estoque_detalhado(item.codigo, quantidade)
            if not sucesso:
                return False, f"Baixa de estoque falhou para '{item.descricao}': {msg}"
            log.append(f"   - {item.descricao}: {msg}")
            for consumo in consumos:
                consumos_prontuario.append({
                    'numero_prontuario': prontuario.numero,
                    'nome_animal': prontuario.nome_animal,
                    'nome_tutor': prontuario.nome_tutor,
                    'codigo_medicamento': item.codigo,
                    'descricao_medicamento': item.descricao,
                    'quantidade': consumo['quantidade'],
                    'lote': consumo['codigo_lote'],
                    'valor_unitario': consumo['preco_compra'],
                    'valor_total': consumo['valor'],
                    'data_hora': datetime.now()
                })

        # Fecha o prontuário
        sucesso, msg = self.gerenciador_prontuarios.fechar_prontuario(numero_prontuario)
        if not sucesso:
            return False, msg
        log.append(f"2. {msg}")

        # Pagamento
        valor_medicamentos = prontuario.calcular_total_medicamentos()
        valor_procedimentos = prontuario.calcular_total_procedimentos()
        sucesso, msg = self.gerenciador_pagamento.registrar_pagamento(
            numero_prontuario, nome_pagador, forma_norm,
            valor_medicamentos, valor_procedimentos, num_parcelas
        )
        if not sucesso:
            return False, msg
        log.append(f"3. {msg}")
        log.append(f"   Medicamentos: R$ {valor_medicamentos:.2f} | Procedimentos: R$ {valor_procedimentos:.2f} | Total: R$ {prontuario.calcular_total():.2f}")

        self.consumos.extend(consumos_prontuario)
        log.append("=== ATENDIMENTO CONCLUÍDO ===")
        return True, "\n".join(log)

    def relatorio_consumo(self):
        """Gera relatório do que foi consumido por tutor/animal."""
        if not self.consumos:
            return "Nenhum consumo registrado."

        relatorio = ["=== CONSUMO DE MEDICAMENTOS ==="]
        for consumo in self.consumos:
            relatorio.append(f"Prontuário #{consumo['numero_prontuario']} | Animal: {consumo['nome_animal']} | Tutor: {consumo['nome_tutor']}")
            relatorio.append(f"  Medicamento: {consumo['descricao_medicamento']} ({consumo['codigo_medicamento']})")
            relatorio.append(f"  Quantidade: {consumo['quantidade']} | Lote: {consumo['lote']} | Valor: R$ {consumo['valor_total']:.2f}")
            relatorio.append("")
        return "\n".join(relatorio)

    # ===== FLUXO COMPLETO DE ATENDIMENTO =====
    def atendimento_completo(self, nome_animal, nome_tutor, queixa, veterinario,
                             forma_pagamento="dinheiro", nome_pagador=None,
                             num_parcelas=1, emergencia=False,
                             itens_alterados=None, medicamentos=None, procedimentos=None):
        """
        Simula um atendimento completo do início ao fim.
        Retorna (sucesso, log).
        """
        if nome_pagador is None:
            nome_pagador = nome_tutor
        if itens_alterados is None:
            itens_alterados = ["Estômago", "Pulmões"]
        if medicamentos is None:
            medicamentos = [{"codigo": "MED-AMOX", "descricao": "Amoxicilina", "valor": 80.0, "quantidade": 1}]
        if procedimentos is None:
            procedimentos = [{"codigo": "PROC-CONS", "descricao": "Consulta veterinária", "valor": 150.0}]

        log = []
        log.append("=== INÍCIO DO ATENDIMENTO ===")

        # 1. Animal entra na fila
        sucesso, msg = self.adicionar_animal_fila(nome_animal, nome_tutor, queixa, emergencia)
        log.append(f"1. Animal na fila: {msg}")

        # 2. Consultório livre -> próximo animal
        sucesso, proximo = self.consultorio_liberado()
        if not proximo:
            log.append("2. Nenhum animal disponível")
            return False, "\n".join(log)
        log.append(f"2. Animal chamado para atendimento: {proximo.nome_animal} (Tutor: {proximo.nome_tutor})")

        # 3. Abre prontuário
        sucesso, prontuario = self.abrir_prontuario(proximo.nome_animal, proximo.nome_tutor, veterinario)
        log.append(f"3. Prontuário aberto: #{prontuario.numero}")

        # 4. Diagnóstico: marca estruturas alteradas
        log.append("4. Diagnóstico realizado:")
        for nome in itens_alterados:
            sucesso, msg = self.marcar_alterado(nome)
            log.append(f"   - {msg}")

        # 5. Inclui medicamentos e procedimentos no prontuário
        log.append("5. Itens incluídos no prontuário (baixa de estoque no fechamento):")
        for med in medicamentos:
            sucesso, msg = self.adicionar_medicamento_prontuario(
                prontuario.numero, med["codigo"], med.get("descricao", med["codigo"]),
                med.get("valor", 0.0), med.get("quantidade", 1)
            )
            log.append(f"   - {msg}: {med.get('descricao', med['codigo'])}")
        for proc in procedimentos:
            sucesso, msg = self.adicionar_procedimento_prontuario(
                prontuario.numero, proc["codigo"], proc.get("descricao", proc["codigo"]),
                proc.get("valor", 0.0)
            )
            log.append(f"   - {msg}: {proc.get('descricao', proc['codigo'])}")

        # 6. Alta
        sucesso, msg = self.dar_alta_prontuario(prontuario.numero)
        log.append(f"6. {msg}")

        # 7. Fechamento: baixa de estoque + prontuário + pagamento
        sucesso, log_conclusao = self.concluir_atendimento(
            prontuario.numero, nome_pagador, forma_pagamento, num_parcelas
        )
        log.append(log_conclusao)
        if not sucesso:
            return False, "\n".join(log)

        return True, "\n".join(log)

    # ===== RELATÓRIOS =====
    def relatorio_geral(self):
        """Gera relatório geral do sistema."""
        relatorio = []
        relatorio.append("=== RELATÓRIO GERAL DA CLÍNICA ===")
        relatorio.append("")

        relatorio.append("--- TUTORES ---")
        tutores = self.gerenciador_tutores.listar_todos_tutores()
        relatorio.append(f"Total de tutores: {len(tutores)}")
        relatorio.append("")

        relatorio.append("--- ESTOQUE ---")
        alertas = self.gerenciador_estoque.verificar_alertas()
        relatorio.append(f"Produtos com estoque baixo: {len(alertas)}")
        relatorio.append("")

        relatorio.append("--- FILA DE ESPERA ---")
        relatorio.append(f"Animais aguardando: {self.gerenciador_atendimento.tamanho_total()}")
        relatorio.append("")

        relatorio.append("--- PRONTUÁRIOS ---")
        abertos = self.gerenciador_prontuarios.listar_prontuarios_abertos()
        fechados = self.gerenciador_prontuarios.listar_prontuarios_fechados()
        relatorio.append(f"Prontuários abertos: {len(abertos)}")
        relatorio.append(f"Prontuários fechados: {len(fechados)}")
        relatorio.append("")

        relatorio.append("--- PAGAMENTOS ---")
        pagamentos = self.gerenciador_pagamento.listar_todos_pagamentos()
        relatorio.append(f"Total de pagamentos: {len(pagamentos)}")
        relatorio.append(f"Total recebido: R$ {self.gerenciador_pagamento.calcular_total_recebido():.2f}")
        relatorio.append("")

        relatorio.append("--- CONSUMO DE MEDICAMENTOS ---")
        relatorio.append(f"Registros de consumo: {len(self.consumos)}")
        total_consumo = sum(c['valor_total'] for c in self.consumos)
        relatorio.append(f"Valor total consumido (preço de compra): R$ {total_consumo:.2f}")
        relatorio.append("")

        return "\n".join(relatorio)
