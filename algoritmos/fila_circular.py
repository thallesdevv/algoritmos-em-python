"""Fila circular.

Fila FIFO de capacidade fixa, também chamada de *ring buffer*. Os itens ficam
num vetor alocado uma única vez; ao passar da última posição, os índices voltam
para a primeira (resto da divisão pela capacidade), reaproveitando o espaço
liberado na frente. Diferente de ``algoritmos/fila.py``, o vetor nunca cresce:
com a fila cheia, ou o novo item é recusado, ou ele toma o lugar do mais antigo.

O segundo modo serve para guardar só os últimos itens de um fluxo, como as
linhas recentes de um log ou as amostras de um sensor.

Complexidade: O(1) de tempo no pior caso para enfileirar, desenfileirar e
consultar as pontas; O(n) para percorrer os n itens. O(c) de memória, sendo c
a capacidade.
"""

from collections.abc import Iterator
from typing import Any


class FilaCircular:
    """Fila com espaço para no máximo ``capacidade`` itens.

    Com ``sobrescrever=True``, enfileirar na fila cheia descarta o item mais
    antigo; caso contrário, lança ``OverflowError``.

    >>> fila = FilaCircular(2)
    >>> fila.enfileirar("a")
    >>> fila.enfileirar("b")
    >>> fila.desenfileirar()
    'a'
    >>> fila.enfileirar("c")
    >>> list(fila)
    ['b', 'c']

    >>> ultimos = FilaCircular(3, sobrescrever=True)
    >>> for numero in range(10):
    ...     ultimos.enfileirar(numero)
    >>> list(ultimos)
    [7, 8, 9]
    """

    def __init__(self, capacidade: int, sobrescrever: bool = False) -> None:
        if isinstance(capacidade, bool) or not isinstance(capacidade, int):
            raise ValueError("a capacidade deve ser um número inteiro")
        if capacidade < 1:
            raise ValueError("a capacidade deve ser pelo menos 1")
        self._vetor: list[Any] = [None] * capacidade
        self._sobrescrever = sobrescrever
        self._inicio = 0
        self._tamanho = 0

    @property
    def capacidade(self) -> int:
        """Quantidade máxima de itens.

        >>> FilaCircular(5).capacidade
        5
        >>> FilaCircular(0)
        Traceback (most recent call last):
            ...
        ValueError: a capacidade deve ser pelo menos 1
        """
        return len(self._vetor)

    def enfileirar(self, valor: Any) -> None:
        """Coloca ``valor`` no fim da fila.

        >>> fila = FilaCircular(1)
        >>> fila.enfileirar(10)
        >>> fila.enfileirar(20)
        Traceback (most recent call last):
            ...
        OverflowError: a fila está cheia

        >>> fila = FilaCircular(1, sobrescrever=True)
        >>> fila.enfileirar(10)
        >>> fila.enfileirar(20)
        >>> fila.frente()
        20
        """
        if self.esta_cheia():
            if not self._sobrescrever:
                raise OverflowError("a fila está cheia")
            # Com a fila cheia, a próxima posição livre seria a do item mais
            # antigo: o novo valor entra ali e a frente avança uma posição.
            self._vetor[self._inicio] = valor
            self._inicio = (self._inicio + 1) % self.capacidade
            return
        fim = (self._inicio + self._tamanho) % self.capacidade
        self._vetor[fim] = valor
        self._tamanho += 1

    def desenfileirar(self) -> Any:
        """Remove e retorna o item da frente (o mais antigo).

        >>> fila = FilaCircular(2)
        >>> fila.enfileirar(10)
        >>> fila.desenfileirar()
        10
        >>> fila.desenfileirar()
        Traceback (most recent call last):
            ...
        IndexError: a fila está vazia
        """
        valor = self.frente()
        # Solta a referência para o item removido poder ser liberado.
        self._vetor[self._inicio] = None
        self._inicio = (self._inicio + 1) % self.capacidade
        self._tamanho -= 1
        return valor

    def frente(self) -> Any:
        """Retorna o item mais antigo sem removê-lo.

        >>> fila = FilaCircular(2)
        >>> fila.enfileirar(10)
        >>> fila.enfileirar(20)
        >>> fila.frente()
        10
        >>> FilaCircular(2).frente()
        Traceback (most recent call last):
            ...
        IndexError: a fila está vazia
        """
        if self.esta_vazia():
            raise IndexError("a fila está vazia")
        return self._vetor[self._inicio]

    def fim(self) -> Any:
        """Retorna o item mais recente sem removê-lo.

        >>> fila = FilaCircular(2)
        >>> fila.enfileirar(10)
        >>> fila.enfileirar(20)
        >>> fila.fim()
        20
        >>> FilaCircular(2).fim()
        Traceback (most recent call last):
            ...
        IndexError: a fila está vazia
        """
        if self.esta_vazia():
            raise IndexError("a fila está vazia")
        return self._vetor[(self._inicio + self._tamanho - 1) % self.capacidade]

    def esta_vazia(self) -> bool:
        """Indica se a fila não tem itens.

        >>> fila = FilaCircular(1)
        >>> fila.esta_vazia()
        True
        >>> fila.enfileirar(None)
        >>> fila.esta_vazia()
        False
        """
        return self._tamanho == 0

    def esta_cheia(self) -> bool:
        """Indica se todas as posições estão ocupadas.

        >>> fila = FilaCircular(1)
        >>> fila.esta_cheia()
        False
        >>> fila.enfileirar(None)
        >>> fila.esta_cheia()
        True
        """
        return self._tamanho == self.capacidade

    def __len__(self) -> int:
        """Retorna a quantidade de itens guardados.

        >>> fila = FilaCircular(3)
        >>> len(fila)
        0
        >>> fila.enfileirar("a")
        >>> len(fila)
        1
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os itens do mais antigo ao mais recente, sem removê-los.

        >>> list(FilaCircular(3))
        []
        >>> fila = FilaCircular(3)
        >>> fila.enfileirar(1)
        >>> fila.enfileirar(2)
        >>> list(fila)
        [1, 2]
        """
        for deslocamento in range(self._tamanho):
            yield self._vetor[(self._inicio + deslocamento) % self.capacidade]

    def __repr__(self) -> str:
        """Mostra os itens, da frente para o fim, e a capacidade.

        >>> fila = FilaCircular(3)
        >>> fila
        FilaCircular([], capacidade=3)
        >>> fila.enfileirar("a")
        >>> fila
        FilaCircular(['a'], capacidade=3)
        """
        return f"FilaCircular({list(self)!r}, capacidade={self.capacidade})"
