"""Heap mínimo.

Árvore binária completa em que nenhum nó é maior que os seus filhos, de modo que
o menor valor fica sempre na raiz. A árvore é guardada numa lista, sem
referências entre nós: os filhos do índice i ficam em 2i + 1 e 2i + 2, e o pai
em (i - 1) // 2. É a estrutura usual para filas de prioridade.

Ao inserir, o valor entra no fim e sobe enquanto for menor que o pai. Ao extrair
o mínimo, o último valor ocupa a raiz e desce, trocando com o menor filho.

Complexidade: O(log n) de tempo para inserir e extrair, O(1) para consultar o
mínimo e O(n) para construir o heap a partir de n itens. O(n) de memória.
"""

from collections.abc import Iterable
from typing import Any


def _validar(valor: Any) -> None:
    """Lança ``ValueError`` se ``valor`` não for igual a si mesmo, como NaN.

    >>> _validar(1)
    >>> _validar(float("nan"))
    Traceback (most recent call last):
        ...
    ValueError: valor não ordenável: nan
    """
    if valor != valor:
        raise ValueError(f"valor não ordenável: {valor!r}")


class HeapMinimo:
    """Heap mínimo, opcionalmente iniciado com ``itens``. Aceita repetidos.

    >>> heap = HeapMinimo([5, 2, 8, 1])
    >>> heap.minimo()
    1
    >>> [heap.extrair_minimo() for _ in range(len(heap))]
    [1, 2, 5, 8]
    """

    def __init__(self, itens: Iterable[Any] = ()) -> None:
        self._itens = list(itens)
        for item in self._itens:
            _validar(item)
        # As folhas já são heaps; basta descer os nós internos, do último à raiz.
        for indice in range(len(self._itens) // 2 - 1, -1, -1):
            self._descer(indice)

    def inserir(self, valor: Any) -> None:
        """Insere ``valor``, ou lança ``ValueError`` se ele não for ordenável.

        >>> heap = HeapMinimo([4, 7])
        >>> heap.inserir(3)
        >>> heap.minimo()
        3
        >>> heap.inserir(float("nan"))
        Traceback (most recent call last):
            ...
        ValueError: valor não ordenável: nan
        """
        _validar(valor)
        self._itens.append(valor)
        self._subir(len(self._itens) - 1)

    def minimo(self) -> Any:
        """Retorna o menor valor sem removê-lo.

        Lança ``ValueError`` se o heap estiver vazio.

        >>> HeapMinimo([5, 2, 8]).minimo()
        2
        >>> HeapMinimo().minimo()
        Traceback (most recent call last):
            ...
        ValueError: o heap está vazio
        """
        if not self._itens:
            raise ValueError("o heap está vazio")
        return self._itens[0]

    def extrair_minimo(self) -> Any:
        """Remove e retorna o menor valor.

        Lança ``ValueError`` se o heap estiver vazio.

        >>> heap = HeapMinimo([5, 2, 8])
        >>> heap.extrair_minimo()
        2
        >>> heap.minimo()
        5
        >>> HeapMinimo().extrair_minimo()
        Traceback (most recent call last):
            ...
        ValueError: o heap está vazio
        """
        menor = self.minimo()
        ultimo = self._itens.pop()
        if self._itens:
            self._itens[0] = ultimo
            self._descer(0)
        return menor

    def _subir(self, indice: int) -> None:
        """Sobe o valor em ``indice`` até que o pai não seja maior que ele.

        >>> heap = HeapMinimo()
        >>> heap._itens = [2, 3, 1]
        >>> heap._subir(2)
        >>> heap._itens
        [1, 3, 2]
        >>> heap._subir(0)
        >>> heap._itens
        [1, 3, 2]
        """
        itens = self._itens
        valor = itens[indice]
        while indice > 0:
            pai = (indice - 1) // 2
            if not valor < itens[pai]:
                break
            itens[indice] = itens[pai]
            indice = pai
        itens[indice] = valor

    def _descer(self, indice: int) -> None:
        """Desce o valor em ``indice`` até que nenhum filho seja menor que ele.

        >>> heap = HeapMinimo()
        >>> heap._itens = [9, 3, 1]
        >>> heap._descer(0)
        >>> heap._itens
        [1, 3, 9]
        >>> heap._descer(0)
        >>> heap._itens
        [1, 3, 9]
        """
        itens = self._itens
        tamanho = len(itens)
        valor = itens[indice]
        while (filho := 2 * indice + 1) < tamanho:
            direita = filho + 1
            if direita < tamanho and itens[direita] < itens[filho]:
                filho = direita
            if not itens[filho] < valor:
                break
            itens[indice] = itens[filho]
            indice = filho
        itens[indice] = valor

    def __len__(self) -> int:
        """Retorna a quantidade de valores.

        >>> len(HeapMinimo())
        0
        >>> len(HeapMinimo([1, 2, 2]))
        3
        """
        return len(self._itens)

    def __repr__(self) -> str:
        """Mostra os valores na ordem interna do heap, com o mínimo primeiro.

        >>> HeapMinimo([3, 2, 1])
        HeapMinimo([1, 2, 3])
        >>> HeapMinimo()
        HeapMinimo([])
        """
        return f"HeapMinimo({self._itens!r})"
