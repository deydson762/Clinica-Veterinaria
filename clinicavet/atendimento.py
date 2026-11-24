"""
Módulo de Controle de Atendimento.

Combinação de estruturas: Fila normal + Fila de emergência (prioridade).
"""

from datetime import datetime

from .estruturas import Fila


# ===== CLASSES DO DOMÍNIO =====
class AnimalEspera:
    """Representa um animal aguardando atendimento."""
    def __init__(self, nome_animal, nome_tutor, queixa, emergencia=False):
        self.nome_animal = nome_animal
        self.nome_tutor = nome_tutor
        self.queixa = queixa
        self.emergencia = emergencia
        self.data_hora_chegada = datetime.now()

    def tempo_espera(self):
        """Retorna o tempo de espera em segundos."""
        return (datetime.now() - self.data_hora_chegada).total_seconds()

    def __str__(self):
        emerg_str = "[EMERGÊNCIA] " if self.emergencia else ""
        tempo = self.tempo_espera()
        return f"{emerg_str}{self.nome_animal} | Tutor: {self.nome_tutor} | {self.queixa} | Espera: {tempo:.0f}s"

    def __repr__(self):
        return self.__str__()


class GerenciadorAtendimento:
    """
    Gerenciador da fila de atendimento.
    Combinação: Fila normal + Fila de emergência (prioridade).
    """
    def __init__(self, num_consultorios=3):
        self.fila_normal = Fila()
        self.fila_emergencia = Fila()
        self.num_consultorios = num_consultorios
        self.consultorios_ocupados = 0

    def adicionar_animal(self, nome_animal, nome_tutor, queixa, emergencia=False):
        """Adiciona um animal à fila de espera."""
        animal = AnimalEspera(nome_animal, nome_tutor, queixa, emergencia)
        if emergencia:
            self.fila_emergencia.enfileirar(animal)
            return True, f"Animal {nome_animal} adicionado à fila de emergência"
        self.fila_normal.enfileirar(animal)
        return True, f"Animal {nome_animal} adicionado à fila normal"

    def proximo_animal(self):
        """
        Retorna o próximo animal a ser atendido.
        Prioridade: fila de emergência > fila normal.
        """
        if not self.fila_emergencia.vazia():
            return self.fila_emergencia.desenfileirar()
        if not self.fila_normal.vazia():
            return self.fila_normal.desenfileirar()
        return None

    def consultorio_liberado(self):
        """Simula a liberação de um consultório e retorna o próximo animal."""
        if self.consultorios_ocupados > 0:
            self.consultorios_ocupados -= 1

        proximo = self.proximo_animal()
        if proximo:
            self.consultorios_ocupados += 1
            return True, proximo
        return False, None

    def tamanho_total(self):
        """Retorna o tamanho total da fila (normal + emergência)."""
        return self.fila_normal.tamanho_fila() + self.fila_emergencia.tamanho_fila()

    def remover_por_nome_animal(self, nome_animal):
        """Remove um animal da fila pelo nome."""
        nova_fila_emergencia = Fila()
        nova_fila_normal = Fila()
        removido = False

        while not self.fila_emergencia.vazia():
            animal = self.fila_emergencia.desenfileirar()
            if animal.nome_animal == nome_animal and not removido:
                removido = True
            else:
                nova_fila_emergencia.enfileirar(animal)

        while not self.fila_normal.vazia():
            animal = self.fila_normal.desenfileirar()
            if animal.nome_animal == nome_animal and not removido:
                removido = True
            else:
                nova_fila_normal.enfileirar(animal)

        self.fila_emergencia = nova_fila_emergencia
        self.fila_normal = nova_fila_normal

        if removido:
            return True, "Animal removido da fila"
        return False, "Animal não encontrado na fila"

    def relatorio_atendimento(self):
        """Gera relatório da fila de espera."""
        relatorio = []
        relatorio.append("=== FILA DE ESPERA ===")
        relatorio.append(f"Consultórios disponíveis: {self.num_consultorios - self.consultorios_ocupados}/{self.num_consultorios}")
        relatorio.append(f"Total aguardando: {self.tamanho_total()}")
        relatorio.append("")

        emergencias = self.fila_emergencia.listar_todos()
        if emergencias:
            relatorio.append("--- FILA DE EMERGÊNCIA (PRIORIDADE) ---")
            for i, animal in enumerate(emergencias, 1):
                relatorio.append(f"{i}. {animal}")
            relatorio.append("")
        else:
            relatorio.append("--- FILA DE EMERGÊNCIA (vazia) ---")
            relatorio.append("")

        normais = self.fila_normal.listar_todos()
        if normais:
            relatorio.append("--- FILA NORMAL ---")
            for i, animal in enumerate(normais, 1):
                relatorio.append(f"{i}. {animal}")
            relatorio.append("")
        else:
            relatorio.append("--- FILA NORMAL (vazia) ---")
            relatorio.append("")

        return "\n".join(relatorio)
