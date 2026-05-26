# Atividade 6 — Estruturas de Dados II

**Disciplina:** Estruturas de Dados II

**Linguagem:** Python

---

## Execução

```bash
python3 lista_prioridade_avancada.py
```

---

## Exercício 1 — m-Heap (3-Heap)

Implementação da classe `MHeap` — uma lista de prioridade usando heap m-ário generalizado (max-heap), onde cada nó possui até $m$ filhos.

### Propriedades do m-Heap

| Propriedade | Descrição |
|---|---|
| Raiz | Sempre contém o maior elemento |
| Pai $\geq$ Filhos | Todo nó é maior ou igual aos seus filhos |
| Árvore completa | Todos os níveis preenchidos, exceto possivelmente o último (preenchido da esquerda para a direita) |
| Pai do nó $i$ | $\lfloor (i-1)/m \rfloor$ |
| $k$-ésimo filho de $i$ | $m \cdot i + k$, com $k \in \{1, 2, \ldots, m\}$ |
| Grau máximo | Cada nó tem no máximo $m$ filhos (neste exercício, $m = 3$) |

### Operações Implementadas

| Método | Descrição | Complexidade |
|---|---|---|
| `inserir(valor)` | Insere valor no heap e faz *sift-up* | $O(\log_m n)$ |
| `remover_maximo()` | Remove e retorna o maior elemento, faz *sift-down* | $O(m \cdot \log_m n)$ |
| `alterar_prioridade(i, valor)` | Altera prioridade do índice $i$ e reposiciona | $O(m \cdot \log_m n)$ |
| `print_tree()` | Imprime estrutura visual da árvore m-ária | $O(n)$ |

### Balanceamento

| Operação | Condição | Ação |
|---|---|---|
| *Sift-up* | Elemento maior que o pai | Troca com o pai até restaurar a propriedade |
| *Sift-down* | Elemento menor que algum filho | Troca com o maior dos $m$ filhos até restaurar a propriedade |

### Conjunto de inserções

$(18, 41, 8, 32, 27, 19, 17, 7, 11, 72, 31, 2, 21, 12, 9, 3, 41, 18)$

### Resultado da Execução

![Exercício 1-1](imagens/ex1_1.png)
![Exercício 1-2](imagens/ex1_2.png)
![Exercício 1-3](imagens/ex1_3.png)
![Exercício 1-4](imagens/ex1_4.png)
![Exercício 1-5](imagens/ex1_5.png)
![Exercício 1-3](imagens/ex1_6.png)
![Exercício 1-4](imagens/ex1_7.png)
![Exercício 1-5](imagens/ex1_8.png)

---

## Exercício 2 — Heap Esquerdista (Leftist Heap)

Implementação das classes `NodoEsquerdista` e `HeapEsquerdista` — uma lista de prioridade baseada em árvore esquerdista (max-heap) com suporte eficiente à operação de fusão.

### Propriedades da Heap Esquerdista

| Propriedade | Descrição |
|---|---|
| Propriedade de heap | Todo nó é maior ou igual aos seus filhos (max-heap) |
| Rank (s-value) | Distância do nó até o descendente nulo mais próximo pelo caminho mais à direita |
| Propriedade leftist | O rank do filho esquerdo é sempre $\geq$ o rank do filho direito |
| Máximo | Sempre na raiz |
| Desbalanceamento controlado | A árvore é intencionalmente mais pesada à esquerda |

### Operações Implementadas

| Método | Descrição | Complexidade |
|---|---|---|
| `inserir(valor)` | Insere valor via fusão com nó unitário | $O(\log n)$ |
| `remover_maximo()` | Remove a raiz e funde as subárvores esquerda e direita | $O(\log n)$ |
| `fusao(outro_heap)` | Funde dois heaps esquerdistas em um só | $O(\log n)$ |
| `print_tree()` | Imprime estrutura visual com rank de cada nó | $O(n)$ |

### Algoritmo de Fusão (Merge)

| Passo | Descrição |
|---|---|
| 1 | Compara as raízes dos dois heaps; a maior se torna a raiz do resultado |
| 2 | Funde recursivamente a subárvore **direita** da raiz maior com o outro heap |
| 3 | Se o rank do filho esquerdo ficar menor que o do direito, troca os filhos |
| 4 | Atualiza o rank: $\text{rank} = \text{rank}(\text{filho direito}) + 1$ |

### Inserção e Remoção via Fusão

| Operação | Estratégia |
|---|---|
| Inserção | Cria um nó unitário e funde com o heap existente |
| Remoção do máximo | Remove a raiz e funde as subárvores esquerda e direita |

### Conjunto de inserções

$(18, 41, 8, 32, 27, 19, 17, 7, 11, 72, 31, 2, 21, 12, 9, 3, 41, 18)$

Após a inserção: retirada dos **5 elementos de maior prioridade** da lista.

### Resultado da Execução

![Exercício 2-1](imagens/ex2_1.png)
![Exercício 2-2](imagens/ex2_2.png)
![Exercício 2-3](imagens/ex2_3.png)
![Exercício 2-4](imagens/ex2_4.png)
![Exercício 2-5](imagens/ex2_5.png)
![Exercício 2-6](imagens/ex2_6.png)
![Exercício 2-7](imagens/ex2_7.png)
