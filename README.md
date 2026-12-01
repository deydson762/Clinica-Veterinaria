# Clínica Veterinária - Sistema de Gestão

Sistema de gestão para clínica veterinária desenvolvido para a disciplina de Estrutura de Dados da Fatec Rio Claro.

## Vídeo de Apresentação

https://youtu.be/OwAcvtWMffw

## Estrutura do Projeto

```
clinicavet/
├── estruturas.py        # Lista encadeada, Fila FIFO e Árvore genérica
├── tutores.py           # Controle de tutores e animais
├── atendimento.py       # Fila de espera com prioridade para emergência
├── diagnostico.py       # Árvore de sistemas do animal
├── estoque.py           # Estoque de medicamentos, vacinas e materiais
├── prontuario.py        # Prontuários de atendimento
├── pagamento.py         # Controle de pagamentos
└── sistema.py           # Integração de todos os módulos

main.py                  # Menu interativo
```

## Combinações de Estruturas de Dados

### 1. Tutores e Animais

**Estruturas envolvidas:**
- `Lista` (encadeada) de tutores
- Cada `Tutor` contém uma `Lista` (encadeada) de animais

**Classes e métodos:**
- `GerenciadorTutores.tutores` - Lista de tutores
- `Tutor.animais` - Lista de animais do tutor
- `GerenciadorTutores.buscar_animal(nome_animal, cpf_tutor)` - Busca o animal dentro do tutor pelo CPF

**Justificativa:**
Um tutor pode ter um ou mais animais, sem limite pré-definido. A lista de tutores com uma lista interna de animais mantém a relação tutor-animal e permite buscar por CPF do tutor ou por nome do animal junto com o CPF.

**Desvantagem de usar uma única estrutura:**
Se usássemos apenas uma lista de animais, perderíamos a relação direta tutor-animal, dificultando listar todos os animais de um tutor ou remover um tutor com seus animais.

---

### 2. Atendimento com Prioridade para Emergência

**Estruturas envolvidas:**
- `Fila` (FIFO) de animais normais
- `Fila` (FIFO) de animais de emergência (prioridade)

**Classes e métodos:**
- `GerenciadorAtendimento.fila_normal` - Fila de animais normais
- `GerenciadorAtendimento.fila_emergencia` - Fila de emergência
- `GerenciadorAtendimento.proximo_animal()` - Verifica emergência primeiro, depois normal
- `GerenciadorAtendimento.consultorio_liberado()` - Indica o próximo animal quando um consultório fica livre

**Justificativa:**
Duas filas separadas implementam a prioridade de emergência de forma simples: emergências são atendidas antes, mas respeitando a ordem de chegada entre si.

**Desvantagem de usar uma única estrutura:**
Uma única fila com campo de prioridade exigiria reordenação ou uma fila de prioridade (heap), desnecessária para dois níveis de prioridade.

---

### 3. Estoque com Múltiplos Lotes

**Estruturas envolvidas:**
- `Lista` (encadeada) de produtos
- Cada `Produto` contém uma `Fila` (FIFO) de lotes

**Classes e métodos:**
- `GerenciadorEstoque.produtos` - Lista de produtos
- `Produto.lotes` - Fila de lotes do produto
- `Produto.baixar_estoque_detalhado(quantidade)` - Consome do lote mais antigo (FIFO)
- `GerenciadorEstoque.baixar_estoque_detalhado(...)` - Retorna os lotes consumidos para controle

**Justificativa:**
A fila garante que a saída consuma sempre o lote mais antigo (FIFO). A lista de produtos permite localizar o produto e, dentro dele, percorrer seus lotes.

**Desvantagem de usar uma única estrutura:**
Uma única lista de lotes exigiria filtrar por produto a cada baixa, sendo menos eficiente e mais complexa.

---

### 4. Prontuário + Estoque + Pagamento (Controle de Consumo)

**Estruturas envolvidas:**
- `Lista` de prontuários (`GerenciadorProntuarios.prontuarios`)
- `Lista` de produtos com `Fila` de lotes (`GerenciadorEstoque`)
- `Lista` de pagamentos (`GerenciadorPagamento.pagamentos`)
- `SistemaClinica.consumos` - Lista de registros de consumo por tutor/animal

**Classes e métodos:**
- `SistemaClinica.concluir_atendimento(...)` - Coordena baixa de estoque, fechamento do prontuário e pagamento
- `GerenciadorEstoque.baixar_estoque_detalhado(...)` - Baixa FIFO e retorna lotes consumidos
- `SistemaClinica.relatorio_consumo()` - Mostra qual tutor/animal consumiu qual medicamento, lote e valor

**Justificativa:**
O fechamento do prontuário precisa conectar três responsabilidades: o que foi prescrito (prontuário), o que saiu do estoque (lotes FIFO) e o que foi pago. Manter registros separados evita misturar regras e permite auditar consumo e valores.

**Desvantagem de usar uma única estrutura:**
Uma única lista combinando prontuário, estoque e pagamento misturaria domínios diferentes e dificultaria aplicar FIFO, validade e fechamento condicionado à alta.

---

## Estruturas de Dados Implementadas

### Lista Encadeada
- Implementação genérica com nós encadeados
- Operações: inserir, remover por chave, buscar por chave, listar
- Usada em: tutores, animais, produtos, lotes (via fila), prontuários, itens, pagamentos

### Fila (FIFO)
- Implementação genérica First In, First Out
- Operações: enfileirar, desenfileirar, ver frente
- Usada em: lotes de estoque, fila normal e fila de emergência

### Árvore Genérica (não binária)
- Implementação onde cada nó pode ter 0 a N filhos
- Percurso em profundidade (pré-ordem)
- Usada em: árvore de sistemas do animal

## Funcionalidades do Sistema

1. **Controle de Tutores e Animais**
   - Cadastrar/remover tutores e animais
   - Buscar tutor por CPF ou animal por nome + CPF do tutor

2. **Controle de Estoque**
   - Cadastrar produtos e lotes
   - Baixa de estoque (FIFO)
   - Descarte de lotes vencidos com registro de perda
   - Ajuste de inventário e alertas de estoque baixo

3. **Controle de Atendimento**
   - Fila de espera com prioridade para emergência
   - Gestão de consultórios

4. **Diagnóstico**
   - Árvore hierárquica de sistemas do animal
   - Marcar estruturas como alteradas ou saudáveis
   - Relatório de diagnóstico

5. **Prontuário**
   - Abrir/fechar prontuário
   - Adicionar/remover medicamentos e procedimentos
   - Alta do animal antes do fechamento

6. **Pagamento**
   - PIX, cartão (à vista/parcelado), dinheiro
   - Registro de pagamentos por prontuário

7. **Controle de Consumo**
   - Baixa de estoque no fechamento do prontuário
   - Registro de qual tutor/animal consumiu qual medicamento, lote e valor

8. **Sistema Integrado**
   - Fluxo completo de atendimento
   - Relatórios gerais

## Como Usar

```python
from datetime import datetime
from clinicavet import SistemaClinica

# Criar sistema
sistema = SistemaClinica()

# Cadastrar tutor e animal
sistema.cadastrar_tutor("Maria Silva", "123.456.789-00", "11-99999-9999")
sistema.cadastrar_animal("123.456.789-00", "Rex", "Cão", "SRD", 3)

# Cadastrar produto e lote
sistema.cadastrar_produto("MED-AMOX", "Amoxicilina", "Lab Vet", 50.0, 80.0, estoque_minimo=1)
sistema.adicionar_lote("MED-AMOX", "L1", datetime.now(), None, 10, 50.0)

# Simular atendimento completo
sucesso, log = sistema.atendimento_completo(
    nome_animal="Rex",
    nome_tutor="Maria Silva",
    queixa="Vômito",
    veterinario="Dra. Ana",
    forma_pagamento="PIX",
    nome_pagador="Maria Silva",
    emergencia=False
)
print(log)
```

## Requisitos

- Python 3.x
- Nenhuma dependência externa (apenas biblioteca padrão)
