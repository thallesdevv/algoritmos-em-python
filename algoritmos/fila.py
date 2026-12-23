"""Fila.

Estrutura FIFO (*first in, first out*): o primeiro item a entrar é o primeiro
a sair. Aqui ela é feita com um vetor circular: os itens ocupam posições
seguidas a partir de ``_inicio`` e, ao chegar ao fim do vetor, continuam do
começo. Assim, remover da frente só avança o índice, sem deslocar os demais
itens como faria ``list.pop(0)``. Quando o vetor enche, a capacidade dobra.

Complexidade: O(1) de tempo para desenfileirar, consultar a frente e obter o
tamanho; O(1) amortizado para enfileirar (O(n) quando o vetor cresce); O(n)
para percorrer. O(n) de memória, sendo n o maior tamanho que a fila já teve.
"""

from collections.abc import Iterable, Iterator
from typing import Any

_CAPACIDADE_INICIAL = 8


class Fila:
    """Fila circular, opcionalmente iniciada com ``itens`` (o primeiro na frente).

    >>> fila = Fila([1, 2])
    >>> fila.enfileirar(3)
    >>> fila.desenfileirar()
    1
    >>> fila.frente()
    2
    >>> len(fila)
    2
    """

    def __init__(self, itens: Iterable[Any] = ()) -> None:
        self._vetor: list[Any] = [None] * _CAPACIDADE_INICIAL
        self._inicio = 0
        self._tamanho = 0
        for item in itens:
            self.enfileirar(item)

    def enfileirar(self, valor: Any) -> None:
        """Coloca ``valor`` no fim da fila.

        >>> fila = Fila()
        >>> fila.enfileirar("a")
        >>> fila.enfileirar("b")
        >>> fila
        Fila(['a', 'b'])
        """
        if self._tamanho == len(self._vetor):
            self._crescer()
        fim = (self._inicio + self._tamanho) % len(self._vetor)
        self._vetor[fim] = valor
        self._tamanho += 1

    def desenfileirar(self) -> Any:
        """Remove e retorna o item da frente.

        Lança ``IndexError`` se a fila estiver vazia, como ``list.pop``.

        >>> Fila([10, 20]).desenfileirar()
        10
        >>> Fila().desenfileirar()
        Traceback (most recent call last):
            ...
        IndexError: a fila está vazia
        """
        valor = self.frente()
        # Solta a referência para o item removido poder ser liberado.
        self._vetor[self._inicio] = None
        self._inicio = (self._inicio + 1) % len(self._vetor)
        self._tamanho -= 1
        return valor

    def frente(self) -> Any:
        """Retorna o item da frente sem removê-lo.

        Lança ``IndexError`` se a fila estiver vazia.

        >>> Fila([10, 20]).frente()
        10
        >>> Fila().frente()
        Traceback (most recent call last):
            ...
        IndexError: a fila está vazia
        """
        if self._tamanho == 0:
            raise IndexError("a fila está vazia")
        return self._vetor[self._inicio]

    def esta_vazia(self) -> bool:
        """Indica se a fila não tem itens.

        >>> Fila().esta_vazia()
        True
        >>> Fila([None]).esta_vazia()
        False
        """
        return self._tamanho == 0

    def _crescer(self) -> None:
        """Dobra a capacidade, realinhando os itens a partir da posição 0.

        >>> fila = Fila(range(8))
        >>> fila._crescer()
        >>> len(fila._vetor)
        16
        >>> fila
        Fila([0, 1, 2, 3, 4, 5, 6, 7])
        """
        novo: list[Any] = [None] * (2 * len(self._vetor))
        for posicao, item in enumerate(self):
            novo[posicao] = item
        self._vetor = novo
        self._inicio = 0

    def __len__(self) -> int:
        """Retorna a quantidade de itens.

        >>> len(Fila())
        0
        >>> len(Fila("abc"))
        3
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os itens da frente para o fim, sem removê-los.

        >>> list(Fila([1, 2, 3]))
        [1, 2, 3]
        >>> list(Fila())
        []
        """
        for deslocamento in range(self._tamanho):
            yield self._vetor[(self._inicio + deslocamento) % len(self._vetor)]

    def __repr__(self) -> str:
        """Mostra os itens da frente para o fim.

        >>> Fila([1, 2, 3])
        Fila([1, 2, 3])
        >>> Fila()
        Fila([])
        """
        return f"Fila({list(self)!r})"
