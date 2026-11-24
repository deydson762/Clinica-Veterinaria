"""
Estruturas de dados genéricas da clínica veterinária.

Separadas das regras de negócio para facilitar reutilização e leitura.
"""


# ===== LISTA ENCADEADA =====
class NoLista:
    """Nó da lista encadeada."""
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Lista:
    """Lista encadeada genérica."""
    def __init__(self):
        self.cabeca = None
        self.tamanho = 0

    def vazia(self):
        return self.cabeca is None

    def tamanho_lista(self):
        return self.tamanho

    def inserir_final(self, dado):
        novo_no = NoLista(dado)
        if self.vazia():
            self.cabeca = novo_no
        else:
            atual = self.cabeca
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo_no
        self.tamanho += 1

    def remover_por_chave(self, chave, funcao_chave):
        if self.vazia():
            return False
        if funcao_chave(self.cabeca.dado) == chave:
            self.cabeca = self.cabeca.proximo
            self.tamanho -= 1
            return True
        atual = self.cabeca
        while atual.proximo is not None:
            if funcao_chave(atual.proximo.dado) == chave:
                atual.proximo = atual.proximo.proximo
                self.tamanho -= 1
                return True
            atual = atual.proximo
        return False

    def buscar(self, chave, funcao_chave):
        atual = self.cabeca
        while atual is not None:
            if funcao_chave(atual.dado) == chave:
                return atual.dado
            atual = atual.proximo
        return None

    def listar_todos(self):
        elementos = []
        atual = self.cabeca
        while atual is not None:
            elementos.append(atual.dado)
            atual = atual.proximo
        return elementos


# ===== FILA (FIFO) =====
class NoFila:
    """Nó da fila."""
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class Fila:
    """Fila genérica FIFO."""
    def __init__(self):
        self.frente = None
        self.tras = None
        self.tamanho = 0

    def vazia(self):
        return self.frente is None

    def tamanho_fila(self):
        return self.tamanho

    def enfileirar(self, dado):
        novo_no = NoFila(dado)
        if self.vazia():
            self.frente = novo_no
            self.tras = novo_no
        else:
            self.tras.proximo = novo_no
            self.tras = novo_no
        self.tamanho += 1

    def desenfileirar(self):
        if self.vazia():
            return None
        dado = self.frente.dado
        self.frente = self.frente.proximo
        if self.frente is None:
            self.tras = None
        self.tamanho -= 1
        return dado

    def frente_fila(self):
        if self.vazia():
            return None
        return self.frente.dado

    def listar_todos(self):
        elementos = []
        atual = self.frente
        while atual is not None:
            elementos.append(atual.dado)
            atual = atual.proximo
        return elementos


# ===== ÁRVORE GENÉRICA =====
class NoArvore:
    """Nó da árvore genérica (0 a N filhos)."""
    def __init__(self, dado):
        self.dado = dado
        self.filhos = []

    def adicionar_filho(self, filho):
        self.filhos.append(filho)

    def remover_filho(self, filho):
        if filho in self.filhos:
            self.filhos.remove(filho)

    def numero_filhos(self):
        return len(self.filhos)

    def __str__(self):
        return str(self.dado)


class Arvore:
    """Árvore genérica (não binária e não de busca)."""
    def __init__(self, raiz=None):
        self.raiz = raiz

    def vazia(self):
        return self.raiz is None

    def percurso_pre_ordem(self, no=None, resultado=None, nivel=0):
        """Percurso em profundidade (pré-ordem), retornando (dado, nível)."""
        if resultado is None:
            resultado = []
        if no is None:
            no = self.raiz

        if no is not None:
            resultado.append((no.dado, nivel))
            for filho in no.filhos:
                self.percurso_pre_ordem(filho, resultado, nivel + 1)

        return resultado

    def exibir_indentada(self):
        """Exibe a árvore de forma indentada."""
        if self.vazia():
            return "Árvore vazia"

        resultado = self.percurso_pre_ordem()
        linhas = []
        for dado, nivel in resultado:
            indent = "  " * nivel
            linhas.append(f"{indent}{dado}")
        return "\n".join(linhas)

    def buscar(self, chave, funcao_chave=None, no=None):
        """Busca um nó na árvore pela chave."""
        if no is None:
            no = self.raiz

        if no is not None:
            if funcao_chave:
                if funcao_chave(no.dado) == chave:
                    return no
            else:
                if no.dado == chave:
                    return no

            for filho in no.filhos:
                resultado = self.buscar(chave, funcao_chave, filho)
                if resultado is not None:
                    return resultado

        return None

    def __str__(self):
        return self.exibir_indentada()
