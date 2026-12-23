"""Cache LRU (least recently used, o menos usado recentemente).

Guarda pares de chave e valor até uma capacidade fixa. Quando o cache está
cheio e chega uma chave nova, sai a que está há mais tempo sem ser usada, na
aposta de que o que foi usado há pouco será usado de novo em breve.

Combina duas estruturas: um dicionário, que leva da chave ao nó, e uma lista
duplamente ligada, que mantém os nós do menos ao mais recente. Como cada nó
conhece os dois vizinhos, dá para tirá-lo do meio da lista e levá-lo ao fim sem
percorrer nada. Uma sentinela fecha a lista em círculo e evita tratar à parte a
lista vazia e as pontas.

Complexidade: O(1) de tempo, em média, para obter, guardar ou remover, e O(c)
de memória, em que c é a capacidade.
"""

from collections.abc import Hashable, Iterator
from typing import Any


class _No:
    """Nó da lista duplamente ligada, criado apontando para si mesmo.

    >>> _No("a", 1).valor
    1
    >>> no = _No("a", 1)
    >>> no.anterior is no and no.proximo is no
    True
    """

    __slots__ = ("chave", "valor", "anterior", "proximo")

    def __init__(self, chave: Any = None, valor: Any = None) -> None:
        self.chave = chave
        self.valor = valor
        self.anterior: _No = self
        self.proximo: _No = self


class CacheLRU:
    """Cache com no máximo ``capacidade`` itens, que descarta o menos recente.

    Lança ``ValueError`` se a capacidade não for um inteiro positivo.

    >>> cache = CacheLRU(2)
    >>> cache.guardar("a", 1)
    >>> cache.guardar("b", 2)
    >>> cache.obter("a")
    1
    >>> cache.guardar("c", 3)
    >>> cache
    CacheLRU(2, [('a', 1), ('c', 3)])
    >>> CacheLRU(0)
    Traceback (most recent call last):
        ...
    ValueError: a capacidade deve ser um inteiro positivo
    """

    def __init__(self, capacidade: int) -> None:
        if (
            not isinstance(capacidade, int)
            or isinstance(capacidade, bool)
            or capacidade < 1
        ):
            raise ValueError("a capacidade deve ser um inteiro positivo")
        self._capacidade = capacidade
        self._nos: dict[Hashable, _No] = {}
        # O próximo da sentinela é o menos recente; o anterior, o mais recente.
        self._sentinela = _No()

    @property
    def capacidade(self) -> int:
        """Quantidade máxima de itens.

        >>> CacheLRU(3).capacidade
        3
        >>> CacheLRU(1).capacidade
        1
        """
        return self._capacidade

    def obter(self, chave: Hashable, padrao: Any = None) -> Any:
        """Retorna o valor de ``chave``, que passa a ser a mais recente.

        Se a chave não estiver no cache, retorna ``padrao``.

        >>> cache = CacheLRU(2)
        >>> cache.guardar("a", 1)
        >>> cache.obter("a")
        1
        >>> cache.obter("z", "ausente")
        'ausente'
        """
        no = self._nos.get(chave)
        if no is None:
            return padrao
        self._desligar(no)
        self._ligar_no_fim(no)
        return no.valor

    def guardar(self, chave: Hashable, valor: Any) -> None:
        """Associa ``valor`` a ``chave``, que passa a ser a mais recente.

        Se a chave já existir, o valor é trocado e ninguém é descartado. Se for
        nova e o cache estiver cheio, a menos recente sai.

        >>> cache = CacheLRU(1)
        >>> cache.guardar("a", 1)
        >>> cache.guardar("a", 10)
        >>> cache
        CacheLRU(1, [('a', 10)])
        >>> cache.guardar("b", 2)
        >>> cache
        CacheLRU(1, [('b', 2)])
        """
        no = self._nos.get(chave)
        if no is not None:
            no.valor = valor
            self._desligar(no)
            self._ligar_no_fim(no)
            return
        if len(self._nos) == self._capacidade:
            self.remover(self._sentinela.proximo.chave)
        no = _No(chave, valor)
        self._nos[chave] = no
        self._ligar_no_fim(no)

    def remover(self, chave: Hashable) -> Any:
        """Remove ``chave`` e retorna o valor que ela tinha.

        Lança ``ValueError`` se a chave não estiver no cache.

        >>> cache = CacheLRU(2)
        >>> cache.guardar("a", 1)
        >>> cache.remover("a")
        1
        >>> cache.remover("a")
        Traceback (most recent call last):
            ...
        ValueError: chave não encontrada: 'a'
        """
        if chave not in self._nos:
            raise ValueError(f"chave não encontrada: {chave!r}")
        no = self._nos.pop(chave)
        self._desligar(no)
        return no.valor

    def _desligar(self, no: _No) -> None:
        """Tira ``no`` da lista, unindo os vizinhos dele.

        >>> cache = CacheLRU(2)
        >>> cache.guardar("a", 1)
        >>> cache.guardar("b", 2)
        >>> cache._desligar(cache._sentinela.proximo)
        >>> list(cache)
        ['b']
        >>> cache._desligar(cache._sentinela.proximo)
        >>> list(cache)
        []
        """
        no.anterior.proximo = no.proximo
        no.proximo.anterior = no.anterior

    def _ligar_no_fim(self, no: _No) -> None:
        """Põe ``no`` no fim da lista, a posição do mais recente.

        >>> cache = CacheLRU(2)
        >>> cache._ligar_no_fim(_No("a", 1))
        >>> list(cache)
        ['a']
        >>> cache._ligar_no_fim(_No("b", 2))
        >>> list(cache)
        ['a', 'b']
        """
        ultimo = self._sentinela.anterior
        no.anterior = ultimo
        no.proximo = self._sentinela
        ultimo.proximo = no
        self._sentinela.anterior = no

    def __contains__(self, chave: Hashable) -> bool:
        """Indica se ``chave`` está no cache, sem contar como uso.

        >>> cache = CacheLRU(1)
        >>> cache.guardar("a", 1)
        >>> "a" in cache
        True
        >>> "b" in cache
        False
        """
        return chave in self._nos

    def __len__(self) -> int:
        """Retorna a quantidade de itens guardados.

        >>> len(CacheLRU(5))
        0
        >>> cache = CacheLRU(5)
        >>> cache.guardar("a", 1)
        >>> len(cache)
        1
        """
        return len(self._nos)

    def __iter__(self) -> Iterator[Any]:
        """Percorre as chaves da menos à mais recente, sem contar como uso.

        >>> cache = CacheLRU(2)
        >>> list(cache)
        []
        >>> cache.guardar("a", 1)
        >>> cache.guardar("b", 2)
        >>> list(cache)
        ['a', 'b']
        """
        atual = self._sentinela.proximo
        while atual is not self._sentinela:
            yield atual.chave
            atual = atual.proximo

    def __repr__(self) -> str:
        """Mostra a capacidade e os itens, do menos ao mais recente.

        >>> CacheLRU(2)
        CacheLRU(2, [])
        >>> cache = CacheLRU(2)
        >>> cache.guardar("a", 1)
        >>> cache
        CacheLRU(2, [('a', 1)])
        """
        itens = [(chave, self._nos[chave].valor) for chave in self]
        return f"CacheLRU({self._capacidade}, {itens!r})"
