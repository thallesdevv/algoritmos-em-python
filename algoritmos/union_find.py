"""Union-Find.

Mantém uma coleção de elementos dividida em conjuntos disjuntos, respondendo
rapidamente se dois elementos estão no mesmo conjunto e unindo dois conjuntos.
Também é chamada de conjuntos disjuntos (DSU). É usada, por exemplo, no
algoritmo de Kruskal e para achar componentes conexos de um grafo.

Cada conjunto é uma árvore em que todo nó aponta para o pai, e a raiz representa
o conjunto. Duas otimizações mantêm as árvores baixas: na união, a raiz da menor
árvore passa a apontar para a da maior; na busca, os nós visitados passam a
apontar direto para a raiz (compressão de caminho).

Complexidade: O(α(n)) de tempo amortizado por operação, em que α é a inversa da
função de Ackermann, na prática no máximo 4. O(n) de memória.
"""

from collections.abc import Hashable, Iterable


class UnionFind:
    """Conjuntos disjuntos, iniciados com cada item de ``itens`` isolado.

    Os elementos precisam ser hasheáveis. Itens repetidos são ignorados.

    >>> grupos = UnionFind(["ana", "bia", "caio"])
    >>> grupos.unir("ana", "bia")
    True
    >>> grupos.conectados("ana", "bia")
    True
    >>> grupos.conectados("ana", "caio")
    False
    """

    def __init__(self, itens: Iterable[Hashable] = ()) -> None:
        self._pai: dict[Hashable, Hashable] = {}
        # Só o tamanho guardado na raiz de cada conjunto é válido.
        self._tamanho: dict[Hashable, int] = {}
        self._quantidade = 0
        for item in itens:
            self.adicionar(item)

    def adicionar(self, item: Hashable) -> bool:
        """Cria um conjunto só com ``item``.

        Retorna ``False``, sem alterar nada, se ``item`` já existir. Lança
        ``ValueError`` se ``item`` não for igual a si mesmo, como NaN.

        >>> grupos = UnionFind()
        >>> grupos.adicionar(1)
        True
        >>> grupos.adicionar(1)
        False
        """
        if item != item:
            raise ValueError(f"elemento não comparável: {item!r}")
        if item in self._pai:
            return False
        self._pai[item] = item
        self._tamanho[item] = 1
        self._quantidade += 1
        return True

    def encontrar(self, item: Hashable) -> Hashable:
        """Retorna o representante do conjunto de ``item``.

        Lança ``ValueError`` se ``item`` não existir.

        >>> grupos = UnionFind([1, 2])
        >>> grupos.encontrar(2)
        2
        >>> grupos.unir(1, 2)
        True
        >>> grupos.encontrar(1) == grupos.encontrar(2)
        True
        >>> grupos.encontrar(3)
        Traceback (most recent call last):
            ...
        ValueError: elemento desconhecido: 3
        """
        if item not in self._pai:
            raise ValueError(f"elemento desconhecido: {item!r}")
        raiz = item
        while self._pai[raiz] != raiz:
            raiz = self._pai[raiz]
        while item != raiz:
            proximo = self._pai[item]
            self._pai[item] = raiz
            item = proximo
        return raiz

    def unir(self, a: Hashable, b: Hashable) -> bool:
        """Une os conjuntos de ``a`` e ``b``.

        Retorna ``False`` se eles já estavam no mesmo conjunto. Lança
        ``ValueError`` se algum dos dois não existir.

        >>> grupos = UnionFind([1, 2, 3])
        >>> grupos.unir(1, 2)
        True
        >>> grupos.unir(2, 1)
        False
        """
        raiz_a, raiz_b = self.encontrar(a), self.encontrar(b)
        if raiz_a == raiz_b:
            return False
        if self._tamanho[raiz_a] < self._tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a
        self._pai[raiz_b] = raiz_a
        self._tamanho[raiz_a] += self._tamanho[raiz_b]
        self._quantidade -= 1
        return True

    def conectados(self, a: Hashable, b: Hashable) -> bool:
        """Indica se ``a`` e ``b`` estão no mesmo conjunto.

        Lança ``ValueError`` se algum dos dois não existir.

        >>> grupos = UnionFind([1, 2])
        >>> grupos.conectados(1, 1)
        True
        >>> grupos.conectados(1, 2)
        False
        """
        return self.encontrar(a) == self.encontrar(b)

    def tamanho(self, item: Hashable) -> int:
        """Retorna quantos elementos há no conjunto de ``item``.

        Lança ``ValueError`` se ``item`` não existir.

        >>> grupos = UnionFind([1, 2, 3])
        >>> grupos.tamanho(1)
        1
        >>> grupos.unir(1, 3)
        True
        >>> grupos.tamanho(3)
        2
        """
        return self._tamanho[self.encontrar(item)]

    def quantidade_de_conjuntos(self) -> int:
        """Retorna quantos conjuntos disjuntos existem.

        >>> UnionFind().quantidade_de_conjuntos()
        0
        >>> grupos = UnionFind([1, 2, 3])
        >>> grupos.unir(1, 2)
        True
        >>> grupos.quantidade_de_conjuntos()
        2
        """
        return self._quantidade

    def __len__(self) -> int:
        """Retorna a quantidade de elementos, somando todos os conjuntos.

        >>> len(UnionFind())
        0
        >>> len(UnionFind([1, 2, 2]))
        2
        """
        return len(self._pai)
