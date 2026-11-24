"""
Módulo de Controle de Tutores e Animais.

Combinação de estruturas: Lista de tutores, cada um contendo uma Lista de animais.
"""

from .estruturas import Lista


# ===== CLASSES DO DOMÍNIO =====
class Animal:
    """Representa um animal de um tutor."""
    def __init__(self, nome, especie, raca, idade):
        self.nome = nome
        self.especie = especie
        self.raca = raca
        self.idade = idade

    def __str__(self):
        return f"{self.nome} ({self.especie} - {self.raca}, {self.idade} anos)"

    def __repr__(self):
        return self.__str__()


class Tutor:
    """Representa um tutor da clínica."""
    def __init__(self, nome, cpf, telefone):
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.animais = Lista()  # Lista de animais do tutor

    def adicionar_animal(self, animal):
        """Adiciona um animal ao tutor."""
        self.animais.inserir_final(animal)

    def remover_animal(self, nome_animal):
        """Remove um animal pelo nome."""
        return self.animais.remover_por_chave(nome_animal, lambda a: a.nome)

    def buscar_animal(self, nome_animal):
        """Busca um animal pelo nome dentro do tutor."""
        return self.animais.buscar(nome_animal, lambda a: a.nome)

    def listar_animais(self):
        """Retorna lista de todos os animais do tutor."""
        return self.animais.listar_todos()

    def __str__(self):
        return f"{self.nome} (CPF: {self.cpf}, Tel: {self.telefone})"

    def __repr__(self):
        return self.__str__()


class GerenciadorTutores:
    """
    Gerenciador de tutores e animais.
    Combinação: Lista de tutores, cada um contendo uma Lista de animais.
    """
    def __init__(self):
        self.tutores = Lista()

    def cadastrar_tutor(self, nome, cpf, telefone):
        """Cadastra um novo tutor."""
        if self.buscar_tutor(cpf) is not None:
            return False, "Tutor já cadastrado com este CPF"
        tutor = Tutor(nome, cpf, telefone)
        self.tutores.inserir_final(tutor)
        return True, "Tutor cadastrado com sucesso"

    def cadastrar_animal(self, cpf_tutor, nome, especie, raca, idade):
        """Cadastra um animal para um tutor existente."""
        tutor = self.buscar_tutor(cpf_tutor)
        if tutor is None:
            return False, "Tutor não encontrado"
        animal = Animal(nome, especie, raca, idade)
        tutor.adicionar_animal(animal)
        return True, "Animal cadastrado com sucesso"

    def buscar_tutor(self, cpf):
        """Busca um tutor pelo CPF."""
        return self.tutores.buscar(cpf, lambda t: t.cpf)

    def buscar_animal(self, nome_animal, cpf_tutor):
        """
        Busca um animal pelo nome dentro de um tutor específico.
        Percorre a lista de tutores e, para o tutor do CPF informado,
        percorre sua lista de animais.
        """
        tutor = self.buscar_tutor(cpf_tutor)
        if tutor is None:
            return None, None
        animal = tutor.buscar_animal(nome_animal)
        if animal is not None:
            return animal, tutor
        return None, None

    def remover_tutor(self, cpf):
        """Remove um tutor pelo CPF."""
        if self.tutores.remover_por_chave(cpf, lambda t: t.cpf):
            return True, "Tutor removido com sucesso"
        return False, "Tutor não encontrado"

    def remover_animal(self, cpf_tutor, nome_animal):
        """Remove um animal de um tutor específico."""
        tutor = self.buscar_tutor(cpf_tutor)
        if tutor is None:
            return False, "Tutor não encontrado"
        if tutor.remover_animal(nome_animal):
            return True, "Animal removido com sucesso"
        return False, "Animal não encontrado"

    def listar_todos_tutores(self):
        """Retorna todos os tutores."""
        return self.tutores.listar_todos()

    def relatorio_completo(self):
        """Gera relatório completo de tutores e animais."""
        tutores = self.listar_todos_tutores()
        if not tutores:
            return "Nenhum tutor cadastrado."

        relatorio = []
        for tutor in tutores:
            relatorio.append(f"Tutor: {tutor}")
            animais = tutor.listar_animais()
            if animais:
                for animal in animais:
                    relatorio.append(f"  - {animal}")
            else:
                relatorio.append("  (Nenhum animal cadastrado)")
            relatorio.append("")
        return "\n".join(relatorio)
