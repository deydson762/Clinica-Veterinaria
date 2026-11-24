"""
Módulo de Prontuário de Atendimento.

Gerencia os prontuários abertos na clínica.
O prontuário só pode ser fechado depois que o animal receber alta.
"""

from datetime import datetime

from .estruturas import Lista


# ===== CLASSES DO DOMÍNIO =====
class ItemProntuario:
    """Representa um item do prontuário (medicamento ou procedimento)."""
    def __init__(self, codigo, descricao, valor, tipo, quantidade=1):
        self.codigo = codigo
        self.descricao = descricao
        self.valor = valor          # valor unitário
        self.tipo = tipo            # "medicamento" ou "procedimento"
        self.quantidade = quantidade

    def valor_total(self):
        """Retorna o valor total do item (unitário x quantidade)."""
        return self.valor * self.quantidade

    def __str__(self):
        qtd_str = f" x{self.quantidade}" if self.quantidade > 1 else ""
        return f"{self.tipo.upper()}: {self.descricao} ({self.codigo}){qtd_str} - R$ {self.valor_total():.2f}"

    def __repr__(self):
        return self.__str__()


class Prontuario:
    """Representa um prontuário de atendimento."""
    def __init__(self, numero, nome_animal, nome_tutor, veterinario):
        self.numero = numero
        self.nome_animal = nome_animal
        self.nome_tutor = nome_tutor
        self.veterinario = veterinario
        self.data_hora_abertura = datetime.now()
        self.data_hora_fechamento = None
        self.itens = Lista()
        self.alta_concedida = False
        self.fechado = False

    def adicionar_item(self, codigo, descricao, valor, tipo, quantidade=1):
        """Adiciona um item (medicamento ou procedimento) ao prontuário."""
        if self.fechado:
            return False, "Prontuário já fechado, não é possível adicionar itens"
        if tipo not in ("medicamento", "procedimento"):
            return False, "Tipo de item inválido"
        item = ItemProntuario(codigo, descricao, valor, tipo, quantidade)
        self.itens.inserir_final(item)
        return True, f"{tipo} adicionado ao prontuário"

    def remover_item(self, codigo):
        """Remove um item do prontuário pelo código."""
        if self.fechado:
            return False, "Prontuário já fechado, não é possível remover itens"
        if self.itens.remover_por_chave(codigo, lambda i: i.codigo):
            return True, "Item removido do prontuário"
        return False, "Item não encontrado no prontuário"

    def dar_alta(self):
        """Concede alta ao animal."""
        if self.fechado:
            return False, "Prontuário já fechado"
        self.alta_concedida = True
        return True, "Alta concedida ao animal"

    def pode_fechar(self):
        """Verifica se o prontuário pode ser fechado (após a alta)."""
        return self.alta_concedida and not self.fechado

    def fechar(self):
        """Fecha o prontuário."""
        if not self.pode_fechar():
            return False, "Não é possível fechar o prontuário (alta não concedida ou já fechado)"
        self.data_hora_fechamento = datetime.now()
        self.fechado = True
        return True, "Prontuário fechado com sucesso"

    def calcular_total_medicamentos(self):
        """Calcula o total de medicamentos."""
        total = 0
        for item in self.itens.listar_todos():
            if item.tipo == "medicamento":
                total += item.valor_total()
        return total

    def calcular_total_procedimentos(self):
        """Calcula o total de procedimentos."""
        total = 0
        for item in self.itens.listar_todos():
            if item.tipo == "procedimento":
                total += item.valor_total()
        return total

    def calcular_total(self):
        """Calcula o total do prontuário."""
        return self.calcular_total_medicamentos() + self.calcular_total_procedimentos()

    def listar_itens(self):
        """Lista todos os itens do prontuário."""
        return self.itens.listar_todos()

    def __str__(self):
        fechamento_str = f"Fechado em: {self.data_hora_fechamento.strftime('%d/%m/%Y %H:%M')}" if self.fechado else "Aberto"
        return f"Prontuário #{self.numero} | {self.nome_animal} | Tutor: {self.nome_tutor} | Vet: {self.veterinario} | {fechamento_str}"

    def __repr__(self):
        return self.__str__()


class GerenciadorProntuarios:
    """Gerenciador de prontuários de atendimento."""
    def __init__(self):
        self.prontuarios = Lista()
        self.proximo_numero = 1

    def abrir_prontuario(self, nome_animal, nome_tutor, veterinario):
        """Abre um novo prontuário."""
        prontuario = Prontuario(self.proximo_numero, nome_animal, nome_tutor, veterinario)
        self.prontuarios.inserir_final(prontuario)
        self.proximo_numero += 1
        return True, prontuario

    def buscar_prontuario(self, numero):
        """Busca um prontuário pelo número."""
        return self.prontuarios.buscar(numero, lambda p: p.numero)

    def adicionar_item_prontuario(self, numero, codigo, descricao, valor, tipo, quantidade=1):
        """Adiciona um item a um prontuário."""
        prontuario = self.buscar_prontuario(numero)
        if prontuario is None:
            return False, "Prontuário não encontrado"
        return prontuario.adicionar_item(codigo, descricao, valor, tipo, quantidade)

    def remover_item_prontuario(self, numero, codigo):
        """Remove um item de um prontuário."""
        prontuario = self.buscar_prontuario(numero)
        if prontuario is None:
            return False, "Prontuário não encontrado"
        return prontuario.remover_item(codigo)

    def dar_alta_prontuario(self, numero):
        """Concede alta a um animal."""
        prontuario = self.buscar_prontuario(numero)
        if prontuario is None:
            return False, "Prontuário não encontrado"
        return prontuario.dar_alta()

    def fechar_prontuario(self, numero):
        """Fecha um prontuário (somente após a alta)."""
        prontuario = self.buscar_prontuario(numero)
        if prontuario is None:
            return False, "Prontuário não encontrado"
        return prontuario.fechar()

    def listar_todos_prontuarios(self):
        """Lista todos os prontuários."""
        return self.prontuarios.listar_todos()

    def listar_prontuarios_abertos(self):
        """Lista prontuários abertos."""
        return [p for p in self.listar_todos_prontuarios() if not p.fechado]

    def listar_prontuarios_fechados(self):
        """Lista prontuários fechados."""
        return [p for p in self.listar_todos_prontuarios() if p.fechado]

    def relatorio_prontuario(self, numero):
        """Gera relatório detalhado de um prontuário."""
        prontuario = self.buscar_prontuario(numero)
        if prontuario is None:
            return "Prontuário não encontrado"

        relatorio = []
        relatorio.append(f"=== PRONTUÁRIO #{prontuario.numero} ===")
        relatorio.append(f"Animal: {prontuario.nome_animal}")
        relatorio.append(f"Tutor: {prontuario.nome_tutor}")
        relatorio.append(f"Veterinário: {prontuario.veterinario}")
        relatorio.append(f"Abertura: {prontuario.data_hora_abertura.strftime('%d/%m/%Y %H:%M')}")
        if prontuario.data_hora_fechamento:
            relatorio.append(f"Fechamento: {prontuario.data_hora_fechamento.strftime('%d/%m/%Y %H:%M')}")
        relatorio.append(f"Alta concedida: {'Sim' if prontuario.alta_concedida else 'Não'}")
        relatorio.append(f"Status: {'FECHADO' if prontuario.fechado else 'ABERTO'}")
        relatorio.append("")
        relatorio.append("--- ITENS ---")
        itens = prontuario.listar_itens()
        if itens:
            for item in itens:
                relatorio.append(f"  {item}")
        else:
            relatorio.append("  (Nenhum item)")
        relatorio.append("")
        relatorio.append("--- VALORES ---")
        relatorio.append(f"Total medicamentos: R$ {prontuario.calcular_total_medicamentos():.2f}")
        relatorio.append(f"Total procedimentos: R$ {prontuario.calcular_total_procedimentos():.2f}")
        relatorio.append(f"TOTAL: R$ {prontuario.calcular_total():.2f}")

        return "\n".join(relatorio)

    def relatorio_geral(self):
        """Gera relatório geral de todos os prontuários."""
        prontuarios = self.listar_todos_prontuarios()
        if not prontuarios:
            return "Nenhum prontuário cadastrado."

        relatorio = ["=== RELATÓRIO GERAL DE PRONTUÁRIOS ==="]
        relatorio.append(f"Total de prontuários: {len(prontuarios)}")
        relatorio.append(f"Prontuários abertos: {len(self.listar_prontuarios_abertos())}")
        relatorio.append(f"Prontuários fechados: {len(self.listar_prontuarios_fechados())}")
        relatorio.append("")

        for prontuario in prontuarios:
            relatorio.append(f"{prontuario}")
            relatorio.append(f"  Itens: {len(prontuario.listar_itens())}")
            relatorio.append(f"  Total: R$ {prontuario.calcular_total():.2f}")
            relatorio.append("")

        return "\n".join(relatorio)
