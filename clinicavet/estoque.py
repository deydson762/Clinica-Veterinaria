"""
Módulo de Controle de Estoque de Medicamentos, Vacinas e Materiais.

Combinação de estruturas: Lista de produtos, cada um contendo uma Fila de lotes (FIFO).
"""

from datetime import datetime

from .estruturas import Lista, Fila


# ===== CLASSES DO DOMÍNIO =====
class Lote:
    """Representa um lote de produto comprado."""
    def __init__(self, codigo_lote, data_compra, data_validade, quantidade, preco_compra):
        self.codigo_lote = codigo_lote
        self.data_compra = data_compra  # datetime
        self.data_validade = data_validade  # datetime ou None (sem validade)
        self.quantidade = quantidade
        self.preco_compra = preco_compra

    def esta_vencido(self):
        """Verifica se o lote está vencido."""
        if self.data_validade is None:
            return False
        return datetime.now() > self.data_validade

    def __str__(self):
        validade_str = self.data_validade.strftime("%d/%m/%Y") if self.data_validade else "Sem validade"
        return f"Lote {self.codigo_lote} | Qtd: {self.quantidade} | Compra: {self.data_compra.strftime('%d/%m/%Y')} | Validade: {validade_str} | R$ {self.preco_compra:.2f}"

    def __repr__(self):
        return self.__str__()


class Produto:
    """Representa um produto do estoque (medicamento, vacina ou material)."""
    def __init__(self, codigo, nome, fornecedor, preco_compra, preco_venda, estoque_minimo=10):
        self.codigo = codigo
        self.nome = nome
        self.fornecedor = fornecedor
        self.preco_compra = preco_compra
        self.preco_venda = preco_venda
        self.estoque_minimo = estoque_minimo
        self.lotes = Fila()  # Fila de lotes (FIFO)

    def adicionar_lote(self, lote):
        """Adiciona um lote ao produto."""
        self.lotes.enfileirar(lote)

    def quantidade_total(self):
        """Calcula a quantidade total em estoque (soma de todos os lotes)."""
        total = 0
        for lote in self.lotes.listar_todos():
            total += lote.quantidade
        return total

    def abaixo_minimo(self):
        """Verifica se o estoque está abaixo do mínimo."""
        return self.quantidade_total() < self.estoque_minimo

    def remover_lotes_vencidos(self):
        """Remove todos os lotes vencidos e retorna a lista de perdidos."""
        lotes_vencidos = []
        lotes_validos = Fila()
        while not self.lotes.vazia():
            lote = self.lotes.desenfileirar()
            if lote.esta_vencido():
                lotes_vencidos.append(lote)
            else:
                lotes_validos.enfileirar(lote)
        self.lotes = lotes_validos
        return lotes_vencidos

    def baixar_estoque_detalhado(self, quantidade):
        """
        Baixa quantidade do estoque, consumindo do lote mais antigo (FIFO).
        Retorna (sucesso, mensagem, consumos, lotes_vencidos).
        """
        lotes_vencidos = self.remover_lotes_vencidos()

        if self.quantidade_total() < quantidade:
            return False, f"Estoque insuficiente. Disponível: {self.quantidade_total()}, Solicitado: {quantidade}", [], lotes_vencidos

        consumos = []
        restante = quantidade
        while restante > 0 and not self.lotes.vazia():
            lote = self.lotes.frente_fila()
            usar = min(lote.quantidade, restante)
            lote.quantidade -= usar
            restante -= usar
            consumos.append({
                'codigo_lote': lote.codigo_lote,
                'quantidade': usar,
                'preco_compra': lote.preco_compra,
                'valor': usar * lote.preco_compra
            })
            if lote.quantidade == 0:
                self.lotes.desenfileirar()

        return True, f"Baixa de {quantidade} unidades realizada com sucesso", consumos, lotes_vencidos

    def ajustar_inventario(self, nova_quantidade):
        """Ajusta a quantidade em estoque para um valor específico."""
        while not self.lotes.vazia():
            self.lotes.desenfileirar()

        lote = Lote(
            codigo_lote=f"AJUSTE-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            data_compra=datetime.now(),
            data_validade=None,
            quantidade=nova_quantidade,
            preco_compra=0.0
        )
        self.adicionar_lote(lote)
        return True, "Inventário ajustado com sucesso"

    def __str__(self):
        return f"{self.nome} ({self.codigo}) | Fornecedor: {self.fornecedor} | Compra: R$ {self.preco_compra:.2f} | Venda: R$ {self.preco_venda:.2f} | Estoque: {self.quantidade_total()}"

    def __repr__(self):
        return self.__str__()


class GerenciadorEstoque:
    """
    Gerenciador de estoque.
    Combinação: Lista de produtos, cada um contendo uma Fila de lotes (FIFO).
    """
    def __init__(self):
        self.produtos = Lista()
        self.perdas = []  # Registro de perdas (lotes vencidos)

    def cadastrar_produto(self, codigo, nome, fornecedor, preco_compra, preco_venda, estoque_minimo=10):
        """Cadastra um novo produto."""
        if self.buscar_produto(codigo) is not None:
            return False, "Produto já cadastrado com este código"
        produto = Produto(codigo, nome, fornecedor, preco_compra, preco_venda, estoque_minimo)
        self.produtos.inserir_final(produto)
        return True, "Produto cadastrado com sucesso"

    def adicionar_lote(self, codigo_produto, codigo_lote, data_compra, data_validade, quantidade, preco_compra):
        """Adiciona um lote a um produto existente."""
        produto = self.buscar_produto(codigo_produto)
        if produto is None:
            return False, "Produto não encontrado"
        lote = Lote(codigo_lote, data_compra, data_validade, quantidade, preco_compra)
        produto.adicionar_lote(lote)
        return True, "Lote adicionado com sucesso"

    def buscar_produto(self, codigo):
        """Busca um produto pelo código."""
        return self.produtos.buscar(codigo, lambda p: p.codigo)

    def _registrar_perdas(self, produto, lotes_vencidos):
        """Registra lotes vencidos como perda."""
        for lote in lotes_vencidos:
            self.perdas.append({
                'produto': produto.nome,
                'codigo_produto': produto.codigo,
                'lote': lote.codigo_lote,
                'quantidade': lote.quantidade,
                'valor': lote.quantidade * lote.preco_compra
            })

    def baixar_estoque_detalhado(self, codigo_produto, quantidade):
        """
        Baixa quantidade do estoque de um produto.
        Retorna (sucesso, mensagem, consumos).
        """
        produto = self.buscar_produto(codigo_produto)
        if produto is None:
            return False, "Produto não encontrado", []
        sucesso, msg, consumos, lotes_vencidos = produto.baixar_estoque_detalhado(quantidade)
        if lotes_vencidos:
            self._registrar_perdas(produto, lotes_vencidos)
        return sucesso, msg, consumos

    def baixar_estoque(self, codigo_produto, quantidade):
        """Baixa quantidade do estoque de um produto."""
        sucesso, msg, _ = self.baixar_estoque_detalhado(codigo_produto, quantidade)
        return sucesso, msg

    def ajustar_inventario(self, codigo_produto, nova_quantidade):
        """Ajusta o inventário de um produto."""
        produto = self.buscar_produto(codigo_produto)
        if produto is None:
            return False, "Produto não encontrado"
        return produto.ajustar_inventario(nova_quantidade)

    def verificar_alertas(self):
        """Retorna lista de produtos com estoque abaixo do mínimo."""
        alertas = []
        for produto in self.produtos.listar_todos():
            if produto.abaixo_minimo():
                alertas.append(produto)
        return alertas

    def limpar_lotes_vencidos(self):
        """Remove lotes vencidos de todos os produtos e registra perdas."""
        perdas_totais = []
        for produto in self.produtos.listar_todos():
            lotes_vencidos = produto.remover_lotes_vencidos()
            for lote in lotes_vencidos:
                perdas_totais.append({
                    'produto': produto.nome,
                    'codigo_produto': produto.codigo,
                    'lote': lote.codigo_lote,
                    'quantidade': lote.quantidade,
                    'valor': lote.quantidade * lote.preco_compra
                })
        self.perdas.extend(perdas_totais)
        return perdas_totais

    def relatorio_estoque(self):
        """Gera relatório completo do estoque."""
        produtos = self.produtos.listar_todos()
        if not produtos:
            return "Nenhum produto cadastrado."

        relatorio = []
        for produto in produtos:
            relatorio.append(f"Produto: {produto}")
            lotes = produto.lotes.listar_todos()
            if lotes:
                for lote in lotes:
                    relatorio.append(f"  - {lote}")
            else:
                relatorio.append("  (Nenhum lote)")
            if produto.abaixo_minimo():
                relatorio.append("  [ALERTA: Estoque abaixo do mínimo!]")
            relatorio.append("")
        return "\n".join(relatorio)

    def relatorio_perdas(self):
        """Gera relatório de perdas (lotes vencidos)."""
        if not self.perdas:
            return "Nenhuma perda registrada."

        relatorio = ["=== RELATÓRIO DE PERDAS ==="]
        for perda in self.perdas:
            relatorio.append(f"Produto: {perda['produto']} ({perda['codigo_produto']})")
            relatorio.append(f"  Lote: {perda['lote']}")
            relatorio.append(f"  Quantidade: {perda['quantidade']}")
            relatorio.append(f"  Valor perdido: R$ {perda['valor']:.2f}")
            relatorio.append("")
        return "\n".join(relatorio)
