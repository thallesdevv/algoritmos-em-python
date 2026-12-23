"""Pilha.

Estrutura LIFO (*last in, first out*): o último item a entrar é o primeiro a
sair. Aqui ela é feita com nós encadeados: cada nó guarda um valor e aponta
para o nó logo abaixo, e a pilha só precisa conhecer o nó do topo.

Complexidade: O(1) de tempo para empilhar, desempilhar, consultar o topo e
obter o tamanho; O(n) para percorrer. O(n) de memória para n itens.
"""

from collections.abc import Iterable, Iterator
from typing import Any


class _No:
    """Nó interno: um valor e a referência para o nó de baixo."""

    __slots__ = ("valor", "abaixo")

    def __init__(self, valor: Any, abaixo: "_No | None") -> None:
        self.valor = valor
        self.abaixo = abaixo


class Pilha:
    """Pilha encadeada, opcionalmente iniciada com ``itens`` (o último no topo).

    >>> pilha = Pilha([1, 2])
    >>> pilha.empilhar(3)
    >>> pilha.desempilhar()
    3
    >>> pilha.topo()
    2
    >>> len(pilha)
    2
    """

    def __init__(self, itens: Iterable[Any] = ()) -> None:
        self._topo: _No | None = None
        self._tamanho = 0
        for item in itens:
            self.empilhar(item)

    def empilhar(self, valor: Any) -> None:
        """Coloca ``valor`` no topo da pilha.

        >>> pilha = Pilha()
        >>> pilha.empilhar("a")
        >>> pilha.empilhar("b")
        >>> pilha
        Pilha(['a', 'b'])
        """
        self._topo = _No(valor, self._topo)
        self._tamanho += 1

    def desempilhar(self) -> Any:
        """Remove e retorna o item do topo.

        Lança ``IndexError`` se a pilha estiver vazia, como ``list.pop``.

        >>> Pilha([10, 20]).desempilhar()
        20
        >>> Pilha().desempilhar()
        Traceback (most recent call last):
            ...
        IndexError: a pilha está vazia
        """
        if self._topo is None:
            raise IndexError("a pilha está vazia")
        valor = self._topo.valor
        self._topo = self._topo.abaixo
        self._tamanho -= 1
        return valor

    def topo(self) -> Any:
        """Retorna o item do topo sem removê-lo.

        Lança ``IndexError`` se a pilha estiver vazia.

        >>> Pilha([10, 20]).topo()
        20
        >>> Pilha().topo()
        Traceback (most recent call last):
            ...
        IndexError: a pilha está vazia
        """
        if self._topo is None:
            raise IndexError("a pilha está vazia")
        return self._topo.valor

    def esta_vazia(self) -> bool:
        """Indica se a pilha não tem itens.

        >>> Pilha().esta_vazia()
        True
        >>> Pilha([None]).esta_vazia()
        False
        """
        return self._topo is None

    def __len__(self) -> int:
        """Retorna a quantidade de itens.

        >>> len(Pilha())
        0
        >>> len(Pilha("abc"))
        3
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os itens do topo para a base, sem removê-los.

        >>> list(Pilha([1, 2, 3]))
        [3, 2, 1]
        >>> list(Pilha())
        []
        """
        no = self._topo
        while no is not None:
            yield no.valor
            no = no.abaixo

    def __repr__(self) -> str:
        """Mostra os itens da base para o topo.

        >>> Pilha([1, 2, 3])
        Pilha([1, 2, 3])
        >>> Pilha()
        Pilha([])
        """
        return f"Pilha({list(self)[::-1]!r})"
