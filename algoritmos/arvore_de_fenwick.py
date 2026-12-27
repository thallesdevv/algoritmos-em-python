"""Árvore de Fenwick (árvore binária indexada).

Mantém somas de prefixo de uma sequência que muda ao longo do tempo. Cada
posição ``i`` da árvore (contando a partir de 1) guarda a soma de um bloco que
termina em ``i`` e tem tamanho igual ao bit menos significativo de ``i``,
obtido com ``i & -i``. Somar um prefixo é juntar blocos removendo esse bit;
atualizar um elemento é visitar os blocos que o contêm somando esse bit.

Complexidade: O(n) para construir, O(log n) por atualização ou consulta e
O(n) de memória.
"""

from collections.abc import Iterable


class ArvoreDeFenwick:
    """Somas de prefixo e de intervalo com atualização pontual.

    >>> arvore = ArvoreDeFenwick([3, 2, -1, 6, 5])
    >>> arvore.soma_prefixo(3)
    4
    >>> arvore.soma_intervalo(1, 4)
    7
    >>> arvore.adicionar(2, 10)
    >>> arvore.soma_intervalo(1, 4)
    17
    """

    def __init__(self, valores: Iterable[float] = ()) -> None:
        """Constrói a árvore em O(n), repassando cada bloco ao bloco seguinte.

        >>> len(ArvoreDeFenwick([1, 2, 3]))
        3
        >>> ArvoreDeFenwick().soma_prefixo(0)
        0
        """
        self._blocos = [0, *valores]
        for i in range(1, len(self._blocos)):
            proximo = i + (i & -i)
            if proximo < len(self._blocos):
                self._blocos[proximo] += self._blocos[i]

    def __len__(self) -> int:
        return len(self._blocos) - 1

    def adicionar(self, indice: int, delta: float) -> None:
        """Soma ``delta`` ao elemento em ``indice`` (contando a partir de 0).

        >>> arvore = ArvoreDeFenwick([1, 1, 1])
        >>> arvore.adicionar(0, 4)
        >>> arvore.soma_prefixo(1)
        5
        >>> arvore.adicionar(3, 1)
        Traceback (most recent call last):
            ...
        ValueError: indice fora do intervalo
        """
        if not 0 <= indice < len(self):
            raise ValueError("indice fora do intervalo")
        i = indice + 1
        while i < len(self._blocos):
            self._blocos[i] += delta
            i += i & -i

    def soma_prefixo(self, quantidade: int) -> float:
        """Retorna a soma dos primeiros ``quantidade`` elementos.

        >>> ArvoreDeFenwick([1, 2, 3, 4]).soma_prefixo(4)
        10
        >>> ArvoreDeFenwick([1, 2, 3, 4]).soma_prefixo(0)
        0
        """
        if not 0 <= quantidade <= len(self):
            raise ValueError("quantidade fora do intervalo")
        total = 0
        i = quantidade
        while i > 0:
            total += self._blocos[i]
            i -= i & -i
        return total

    def soma_intervalo(self, inicio: int, fim: int) -> float:
        """Retorna a soma dos elementos de ``inicio`` até ``fim``, sem incluir ``fim``.

        >>> ArvoreDeFenwick([1, 2, 3, 4]).soma_intervalo(1, 3)
        5
        >>> ArvoreDeFenwick([1, 2, 3, 4]).soma_intervalo(2, 2)
        0
        """
        if not 0 <= inicio <= fim <= len(self):
            raise ValueError("intervalo invalido")
        return self.soma_prefixo(fim) - self.soma_prefixo(inicio)
