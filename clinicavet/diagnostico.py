"""
Módulo de Árvore de Sistemas do Animal para Diagnóstico.

Árvore genérica (não binária) para representar a hierarquia:
animal -> sistemas -> órgãos/estruturas -> partes menores.
"""

from .estruturas import Arvore, NoArvore


# ===== CLASSES DO DOMÍNIO =====
class EstruturaAnimal:
    """Representa um sistema, órgão ou estrutura do animal."""
    def __init__(self, nome, codigo=None, estado="Saudável"):
        self.nome = nome
        self.codigo = codigo  # código apenas em itens finais da hierarquia
        self.estado = estado  # "Saudável" ou "Alterado"

    def marcar_alterado(self):
        """Marca a estrutura como alterada."""
        self.estado = "Alterado"

    def marcar_saudavel(self):
        """Marca a estrutura como saudável."""
        self.estado = "Saudável"

    def eh_item_final(self):
        """Verifica se é um item final (possui código)."""
        return self.codigo is not None

    def __str__(self):
        codigo_str = f" ({self.codigo})" if self.codigo else ""
        return f"{self.nome}{codigo_str} [{self.estado}]"

    def __repr__(self):
        return self.__str__()


class ArvoreSistemas:
    """
    Árvore de sistemas do animal pré-definida para diagnóstico.
    A estrutura não é editável; serve como base para marcar alterações.
    """
    def __init__(self):
        self.arvore = self._criar_arvore_pre_definida()

    def _criar_arvore_pre_definida(self):
        """Cria a árvore de sistemas conforme o exemplo do enunciado."""
        animal = NoArvore(EstruturaAnimal("Animal"))

        sist_digestorio = NoArvore(EstruturaAnimal("Sistema digestório"))
        estomago = NoArvore(EstruturaAnimal("Estômago", "DIG-ESTOMAGO"))
        intestino = NoArvore(EstruturaAnimal("Intestino", "DIG-INTESTINO"))

        sist_respiratorio = NoArvore(EstruturaAnimal("Sistema respiratório"))
        pulmoes = NoArvore(EstruturaAnimal("Pulmões", "RESP-PULMAO"))
        traqueia = NoArvore(EstruturaAnimal("Traqueia", "RESP-TRAQUEIA"))

        pele = NoArvore(EstruturaAnimal("Pele"))
        pelos = NoArvore(EstruturaAnimal("Pelos", "PELE-PELOS"))
        unhas = NoArvore(EstruturaAnimal("Unhas", "PELE-UNHAS"))

        animal.adicionar_filho(sist_digestorio)
        animal.adicionar_filho(sist_respiratorio)
        animal.adicionar_filho(pele)

        sist_digestorio.adicionar_filho(estomago)
        sist_digestorio.adicionar_filho(intestino)

        sist_respiratorio.adicionar_filho(pulmoes)
        sist_respiratorio.adicionar_filho(traqueia)

        pele.adicionar_filho(pelos)
        pele.adicionar_filho(unhas)

        return Arvore(animal)

    def exibir_arvore(self):
        """Exibe a árvore de sistemas de forma indentada."""
        return self.arvore.exibir_indentada()

    def buscar_estrutura(self, nome):
        """Busca uma estrutura pelo nome."""
        no = self.arvore.buscar(nome, lambda e: e.nome)
        return no.dado if no else None

    def marcar_alterado(self, nome_estrutura):
        """Marca uma estrutura como alterada."""
        estrutura = self.buscar_estrutura(nome_estrutura)
        if estrutura:
            estrutura.marcar_alterado()
            return True, f"Estrutura '{nome_estrutura}' marcada como alterada"
        return False, f"Estrutura '{nome_estrutura}' não encontrada"

    def marcar_saudavel(self, nome_estrutura):
        """Marca uma estrutura como saudável."""
        estrutura = self.buscar_estrutura(nome_estrutura)
        if estrutura:
            estrutura.marcar_saudavel()
            return True, f"Estrutura '{nome_estrutura}' marcada como saudável"
        return False, f"Estrutura '{nome_estrutura}' não encontrada"

    def listar_alterados(self):
        """Lista todas as estruturas marcadas como alteradas."""
        alterados = []
        for estrutura, nivel in self.arvore.percurso_pre_ordem():
            if estrutura.estado == "Alterado":
                alterados.append(estrutura)
        return alterados

    def relatorio_diagnostico(self):
        """Gera relatório de diagnóstico mostrando estruturas alteradas."""
        alterados = self.listar_alterados()
        if not alterados:
            return "Nenhuma estrutura alterada identificada."

        relatorio = ["=== ESTRUTURAS ALTERADAS ==="]
        for estrutura in alterados:
            codigo_str = f" ({estrutura.codigo})" if estrutura.codigo else ""
            relatorio.append(f"- {estrutura.nome}{codigo_str}")
        return "\n".join(relatorio)
