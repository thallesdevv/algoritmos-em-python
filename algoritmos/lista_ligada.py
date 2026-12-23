"""Lista ligada.

Sequência em que cada item fica num nó que aponta para o próximo, em vez de
ocupar posições vizinhas de um vetor. Inserir ou remover no início só troca
uma referência, sem deslocar os demais itens; em troca, chegar a uma posição
do meio exige percorrer os nós desde o início. A lista guarda também o último
nó, para inserir no fim sem percorrê-la.

Complexidade: O(1) de tempo para inserir no início ou no fim, remover do
início e obter o tamanho; O(n) para buscar, remover um valor, inverter e
percorrer. O(n) de memória para os nós; as operações usam O(1) de memória extra.
"""

from collections.abc import Iterable, Iterator
from typing import Any


class _No:
    """Nó da lista: um valor e a referência para o próximo nó.

    >>> _No(1).valor
    1
    >>> _No(1, _No(2)).proximo.valor
    2
    """

    __slots__ = ("valor", "proximo")

    def __init__(self, valor: Any, proximo: "_No | None" = None) -> None:
        self.valor = valor
        self.proximo = proximo


class ListaLigada:
    """Lista simplesmente ligada, opcionalmente iniciada com ``itens``.

    >>> lista = ListaLigada([2, 3])
    >>> lista.inserir_no_inicio(1)
    >>> lista.inserir_no_fim(4)
    >>> lista
    ListaLigada([1, 2, 3, 4])
    >>> len(lista)
    4
    """

    def __init__(self, itens: Iterable[Any] = ()) -> None:
        self._primeiro: _No | None = None
        self._ultimo: _No | None = None
        self._tamanho = 0
        for item in itens:
            self.inserir_no_fim(item)

    def inserir_no_inicio(self, valor: Any) -> None:
        """Coloca ``valor`` antes de todos os itens.

        >>> lista = ListaLigada()
        >>> lista.inserir_no_inicio("b")
        >>> lista.inserir_no_inicio("a")
        >>> lista
        ListaLigada(['a', 'b'])
        """
        self._primeiro = _No(valor, self._primeiro)
        if self._ultimo is None:
            self._ultimo = self._primeiro
        self._tamanho += 1

    def inserir_no_fim(self, valor: Any) -> None:
        """Coloca ``valor`` depois de todos os itens.

        >>> lista = ListaLigada()
        >>> lista.inserir_no_fim("a")
        >>> lista.inserir_no_fim("b")
        >>> lista
        ListaLigada(['a', 'b'])
        """
        novo = _No(valor)
        if self._ultimo is None:
            self._primeiro = novo
        else:
            self._ultimo.proximo = novo
        self._ultimo = novo
        self._tamanho += 1

    def remover_do_inicio(self) -> Any:
        """Remove e retorna o primeiro item.

        Lança ``IndexError`` se a lista estiver vazia, como ``list.pop``.

        >>> ListaLigada([10, 20]).remover_do_inicio()
        10
        >>> ListaLigada().remover_do_inicio()
        Traceback (most recent call last):
            ...
        IndexError: a lista está vazia
        """
        if self._primeiro is None:
            raise IndexError("a lista está vazia")
        valor = self._primeiro.valor
        self._primeiro = self._primeiro.proximo
        if self._primeiro is None:
            self._ultimo = None
        self._tamanho -= 1
        return valor

    def remover(self, valor: Any) -> None:
        """Remove a primeira ocorrência de ``valor``.

        Lança ``ValueError`` se ele não estiver na lista, como ``list.remove``.

        >>> lista = ListaLigada([1, 2, 1])
        >>> lista.remover(1)
        >>> lista
        ListaLigada([2, 1])
        >>> lista.remover(9)
        Traceback (most recent call last):
            ...
        ValueError: valor não encontrado: 9
        """
        anterior, atual = None, self._primeiro
        while atual is not None and atual.valor != valor:
            anterior, atual = atual, atual.proximo
        if atual is None:
            raise ValueError(f"valor não encontrado: {valor!r}")
        if anterior is None:
            self._primeiro = atual.proximo
        else:
            anterior.proximo = atual.proximo
        if atual is self._ultimo:
            self._ultimo = anterior
        self._tamanho -= 1

    def buscar(self, valor: Any) -> int:
        """Retorna a posição da primeira ocorrência de ``valor``, ou -1.

        >>> ListaLigada(["a", "b", "c"]).buscar("c")
        2
        >>> ListaLigada(["a", "b", "c"]).buscar("z")
        -1
        """
        for posicao, item in enumerate(self):
            if item == valor:
                return posicao
        return -1

    def inverter(self) -> None:
        """Inverte a ordem dos itens, religando os nós sem criar outros.

        >>> lista = ListaLigada([1, 2, 3])
        >>> lista.inverter()
        >>> lista
        ListaLigada([3, 2, 1])
        >>> vazia = ListaLigada()
        >>> vazia.inverter()
        >>> vazia
        ListaLigada([])
        """
        anterior, atual = None, self._primeiro
        self._ultimo = self._primeiro
        while atual is not None:
            proximo = atual.proximo
            atual.proximo = anterior
            anterior, atual = atual, proximo
        self._primeiro = anterior

    def esta_vazia(self) -> bool:
        """Indica se a lista não tem itens.

        >>> ListaLigada().esta_vazia()
        True
        >>> ListaLigada([None]).esta_vazia()
        False
        """
        return self._tamanho == 0

    def __len__(self) -> int:
        """Retorna a quantidade de itens.

        >>> len(ListaLigada())
        0
        >>> len(ListaLigada("abc"))
        3
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os itens do primeiro ao último.

        >>> list(ListaLigada([1, 2, 3]))
        [1, 2, 3]
        >>> list(ListaLigada())
        []
        """
        atual = self._primeiro
        while atual is not None:
            yield atual.valor
            atual = atual.proximo

    def __repr__(self) -> str:
        """Mostra os itens do primeiro ao último.

        >>> ListaLigada([1, 2, 3])
        ListaLigada([1, 2, 3])
        >>> ListaLigada()
        ListaLigada([])
        """
        return f"ListaLigada({list(self)!r})"
