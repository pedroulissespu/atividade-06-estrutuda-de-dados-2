class MHeap:
    """Lista de Prioridade implementada com m-Heap (Max-Heap generalizado)."""

    def __init__(self, m=2):
        self.heap = []
        self.m = m

    # ===================== OPERAÇÕES AUXILIARES =====================

    def _pai(self, i):
        return (i - 1) // self.m

    def _filhos(self, i):
        """Retorna os índices dos filhos do nó i."""
        inicio = self.m * i + 1
        return [j for j in range(inicio, min(inicio + self.m, len(self.heap)))]

    def _trocar(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _subir(self, i):
        """Sobe o elemento na posição i até restaurar a propriedade do heap."""
        while i > 0 and self.heap[i] > self.heap[self._pai(i)]:
            self._trocar(i, self._pai(i))
            i = self._pai(i)

    def _descer(self, i):
        """Desce o elemento na posição i até restaurar a propriedade do heap."""
        while True:
            filhos = self._filhos(i)
            if not filhos:
                break
            maior = max(filhos, key=lambda x: self.heap[x])
            if self.heap[maior] > self.heap[i]:
                self._trocar(i, maior)
                i = maior
            else:
                break

    # ===================== INSERÇÃO =====================

    def inserir(self, valor):
        """Insere um valor no heap e restaura a propriedade."""
        self.heap.append(valor)
        self._subir(len(self.heap) - 1)

    # ===================== REMOÇÃO =====================

    def remover_maximo(self):
        """Remove e retorna o maior elemento do heap."""
        if len(self.heap) == 0:
            raise IndexError("Heap vazio")
        if len(self.heap) == 1:
            return self.heap.pop()

        maximo = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._descer(0)
        return maximo

    # ===================== ALTERAÇÃO DE PRIORIDADE =====================

    def alterar_prioridade(self, indice, novo_valor):
        """Altera a prioridade de um elemento e reposiciona no heap."""
        if indice < 0 or indice >= len(self.heap):
            raise IndexError("Índice inválido")

        valor_antigo = self.heap[indice]
        self.heap[indice] = novo_valor

        if novo_valor > valor_antigo:
            self._subir(indice)
        else:
            self._descer(indice)

    # ===================== IMPRESSÃO =====================

    def exibir(self):
        """Retorna a representação em array do heap."""
        return list(self.heap)

    def tamanho(self):
        return len(self.heap)

    def print_tree(self, indice=0, prefixo="", eh_ultimo=True):
        """Imprime a árvore do m-heap de forma visual."""
        if indice >= len(self.heap):
            return ""

        resultado = ""
        conector = "└── " if eh_ultimo else "├── "
        if indice == 0:
            conector = ""
        resultado += prefixo + conector + str(self.heap[indice]) + "\n"

        filhos = self._filhos(indice)
        novo_prefixo = prefixo + ("    " if eh_ultimo or indice == 0 else "│   ")
        for idx, filho in enumerate(filhos):
            resultado += self.print_tree(filho, novo_prefixo, idx == len(filhos) - 1)

        return resultado


class NodoEsquerdista:
    """Nó de uma Heap Esquerdista."""

    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None
        self.rank = 1


class HeapEsquerdista:
    """Heap Esquerdista (Max) com operações de fusão, inserção e retirada."""

    def __init__(self):
        self.raiz = None

    # ===================== OPERAÇÕES AUXILIARES =====================

    def _rank(self, nodo):
        """Retorna o rank (s-value) de um nó."""
        return 0 if nodo is None else nodo.rank

    # ===================== FUSÃO =====================

    def _fusao(self, h1, h2):
        """Funde dois heaps esquerdistas mantendo a propriedade max e leftist."""
        if h1 is None:
            return h2
        if h2 is None:
            return h1

        # Garante que h1 tem o maior valor (max-heap)
        if h1.valor < h2.valor:
            h1, h2 = h2, h1

        # Funde recursivamente com a subárvore direita
        h1.dir = self._fusao(h1.dir, h2)

        # Mantém a propriedade leftist: rank esquerdo >= rank direito
        if self._rank(h1.esq) < self._rank(h1.dir):
            h1.esq, h1.dir = h1.dir, h1.esq

        # Atualiza o rank
        h1.rank = self._rank(h1.dir) + 1

        return h1

    def fusao(self, outro_heap):
        """Funde este heap com outro heap esquerdista."""
        self.raiz = self._fusao(self.raiz, outro_heap.raiz)

    # ===================== INSERÇÃO =====================

    def inserir(self, valor):
        """Insere um valor no heap esquerdista via fusão com nó unitário."""
        novo = NodoEsquerdista(valor)
        self.raiz = self._fusao(self.raiz, novo)

    # ===================== REMOÇÃO =====================

    def remover_maximo(self):
        """Remove e retorna o maior elemento do heap."""
        if self.raiz is None:
            raise IndexError("Heap vazio")

        maximo = self.raiz.valor
        self.raiz = self._fusao(self.raiz.esq, self.raiz.dir)
        return maximo

    # ===================== IMPRESSÃO =====================

    def exibir(self):
        """Retorna lista com os elementos em pré-ordem."""
        resultado = []
        self._pre_ordem(self.raiz, resultado)
        return resultado

    def _pre_ordem(self, nodo, resultado):
        if nodo is None:
            return
        resultado.append(nodo.valor)
        self._pre_ordem(nodo.esq, resultado)
        self._pre_ordem(nodo.dir, resultado)

    def tamanho(self):
        return self._contar(self.raiz)

    def _contar(self, nodo):
        if nodo is None:
            return 0
        return 1 + self._contar(nodo.esq) + self._contar(nodo.dir)

    def print_tree(self, nodo=None, prefixo="", eh_esquerdo=True, primeiro=True):
        """Imprime a árvore esquerdista de forma visual com rank."""
        if primeiro:
            nodo = self.raiz
        if nodo is None:
            return ""

        resultado = ""

        if nodo.dir is not None:
            novo_prefixo = prefixo + ("│   " if eh_esquerdo and not primeiro else "    ")
            resultado += self.print_tree(nodo.dir, novo_prefixo, False, False)

        conector = "└── " if eh_esquerdo else "┌── "
        if primeiro:
            conector = ""
        resultado += prefixo + conector + f"{nodo.valor}(r={nodo.rank})" + "\n"

        if nodo.esq is not None:
            novo_prefixo = prefixo + ("    " if eh_esquerdo or primeiro else "│   ")
            resultado += self.print_tree(nodo.esq, novo_prefixo, True, False)

        return resultado


def _imprimir_mheap(heap, rotulo=""):
    """Função auxiliar para imprimir o estado do m-heap."""
    if rotulo:
        print(f"\n{rotulo}")
    print(f"  Heap (array): {heap.exibir()}")
    print(f"  Árvore ({heap.m}-ária):")
    for linha in heap.print_tree().split("\n"):
        if linha:
            print(f"    {linha}")


def _imprimir_heap_esq(heap, rotulo=""):
    """Função auxiliar para imprimir o estado da heap esquerdista."""
    if rotulo:
        print(f"\n{rotulo}")
    print(f"  Heap (pré-ordem): {heap.exibir()}")
    print(f"  Árvore:")
    for linha in heap.print_tree().split("\n"):
        if linha:
            print(f"    {linha}")


def exercicio_1():
    """
    Exercício 1: m-Heap (3-Heap).
    Implementar uma m-heap com alteração de prioridade, inserção e retirada.
    Mostrar o funcionamento de uma 3-heap na inserção do conjunto
    (18,41,8,32,27,19,17,7,11,72,31,2,21,12,9,3,41,18),
    imprimindo a lista ao fim de cada inserção.
    """
    print("=" * 70)
    print("EXERCÍCIO 1 - m-Heap (3-Heap)")
    print("=" * 70)

    heap = MHeap(m=3)
    valores = [18, 41, 8, 32, 27, 19, 17, 7, 11, 72, 31, 2, 21, 12, 9, 3, 41, 18]

    print(f"\nConjunto de prioridades: {valores}")
    print(f"Tipo: 3-Heap (cada nó tem até 3 filhos)")

    # --- Inserção passo a passo ---
    print("\n" + "-" * 70)
    print("  INSERÇÃO PASSO A PASSO")
    print("-" * 70)

    for i, valor in enumerate(valores):
        heap.inserir(valor)
        _imprimir_mheap(heap, f"Passo {i + 1}: Inserindo {valor}")

    # --- Remoção do máximo ---
    print("\n" + "-" * 70)
    print("  REMOÇÃO DO MÁXIMO")
    print("-" * 70)

    for i in range(3):
        maximo = heap.remover_maximo()
        _imprimir_mheap(heap, f"Remoção {i + 1}: Removido o máximo = {maximo}")

    # --- Alteração de prioridade ---
    print("\n" + "-" * 70)
    print("  ALTERAÇÃO DE PRIORIDADE")
    print("-" * 70)

    print(f"\nHeap atual: {heap.exibir()}")

    indice, novo_valor = 4, 80
    valor_antigo = heap.heap[indice]
    heap.alterar_prioridade(indice, novo_valor)
    _imprimir_mheap(heap, f"Alterando índice {indice} ({valor_antigo}) para {novo_valor}")

    indice, novo_valor = 0, 1
    valor_antigo = heap.heap[indice]
    heap.alterar_prioridade(indice, novo_valor)
    _imprimir_mheap(heap, f"Alterando índice {indice} ({valor_antigo}) para {novo_valor}")


def exercicio_2():
    """
    Exercício 2: Heap Esquerdista.
    Implementar com fusão, inserção e retirada.
    Mostrar a inserção do conjunto (18,41,8,32,27,19,17,7,11,72,31,2,21,12,9,3,41,18),
    imprimindo a lista ao fim de cada inserção.
    Em seguida, mostrar a retirada dos cinco elementos de maior prioridade.
    """
    print("\n" + "=" * 70)
    print("EXERCÍCIO 2 - Heap Esquerdista (Leftist Heap)")
    print("=" * 70)

    heap = HeapEsquerdista()
    valores = [18, 41, 8, 32, 27, 19, 17, 7, 11, 72, 31, 2, 21, 12, 9, 3, 41, 18]

    print(f"\nConjunto de prioridades: {valores}")

    # --- Inserção passo a passo ---
    print("\n" + "-" * 70)
    print("  INSERÇÃO PASSO A PASSO")
    print("-" * 70)

    for i, valor in enumerate(valores):
        heap.inserir(valor)
        _imprimir_heap_esq(heap, f"Passo {i + 1}: Inserindo {valor}")

    # --- Retirada dos 5 elementos de maior prioridade ---
    print("\n" + "-" * 70)
    print("  RETIRADA DOS 5 ELEMENTOS DE MAIOR PRIORIDADE")
    print("-" * 70)

    for i in range(5):
        maximo = heap.remover_maximo()
        _imprimir_heap_esq(heap, f"Remoção {i + 1}: Removido o máximo = {maximo}")


if __name__ == "__main__":
    exercicio_1()
    exercicio_2()
