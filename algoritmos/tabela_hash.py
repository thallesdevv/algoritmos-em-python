"""Tabela hash com encadeamento.

Guarda pares de chave e valor num vetor de baldes. O hash da chave, reduzido
pelo resto da divisão pelo número de baldes, diz em qual deles o par fica.
Duas chaves diferentes podem cair no mesmo balde: é a colisão. No encadeamento,
cada balde é uma lista com todos os pares que caíram ali, e a busca percorre
só essa lista.

Para as listas continuarem curtas, a tabela dobra o número de baldes quando a
quantidade de pares passa de 75% deles. Redistribuir tudo custa O(n), mas isso
acontece tão raramente que o custo médio por inserção continua constante.

Complexidade: O(1) em média para inserir, buscar e remover, O(n) no pior caso
(todas as chaves no mesmo balde). O(n) de memória.
"""

from collections.abc import Hashable, Iterator
from typing import Any

CARGA_MAXIMA = 0.75


class TabelaHash:
    """Mapeamento de chaves para valores, sem ordem garantida.

    >>> tabela = TabelaHash()
    >>> tabela.inserir("ana", 30)
    >>> tabela.inserir("bia", 25)
    >>> tabela.buscar("ana")
    30
    >>> "caio" in tabela
    False
    """

    def __init__(self, capacidade: int = 8) -> None:
        """Cria uma tabela vazia com ``capacidade`` baldes.

        >>> len(TabelaHash())
        0
        >>> TabelaHash(0)
        Traceback (most recent call last):
            ...
        ValueError: a capacidade deve ser positiva
        """
        if capacidade < 1:
            raise ValueError("a capacidade deve ser positiva")
        self._baldes: list[list[tuple[Any, Any]]] = [[] for _ in range(capacidade)]
        self._tamanho = 0

    def __len__(self) -> int:
        return self._tamanho

    def __contains__(self, chave: Hashable) -> bool:
        balde = self._balde(chave)
        return self._posicao(balde, chave) != -1

    def __iter__(self) -> Iterator[Any]:
        """Percorre as chaves, balde por balde."""
        for chave, _ in self.itens():
            yield chave

    @property
    def capacidade(self) -> int:
        """Número atual de baldes."""
        return len(self._baldes)

    def itens(self) -> Iterator[tuple[Any, Any]]:
        """Percorre os pares ``(chave, valor)``, balde por balde.

        >>> tabela = TabelaHash()
        >>> list(tabela.itens())
        []
        >>> tabela.inserir("x", 1)
        >>> list(tabela.itens())
        [('x', 1)]
        """
        for balde in self._baldes:
            yield from balde

    def inserir(self, chave: Hashable, valor: Any) -> None:
        """Associa ``valor`` a ``chave``, trocando o valor antigo se já existir.

        >>> tabela = TabelaHash()
        >>> tabela.inserir("x", 1)
        >>> tabela.inserir("x", 2)
        >>> tabela.buscar("x"), len(tabela)
        (2, 1)
        """
        balde = self._balde(chave)
        posicao = self._posicao(balde, chave)
        if posicao != -1:
            balde[posicao] = (chave, valor)
            return
        balde.append((chave, valor))
        self._tamanho += 1
        if self._tamanho > CARGA_MAXIMA * len(self._baldes):
            self._redimensionar(2 * len(self._baldes))

    def buscar(self, chave: Hashable, padrao: Any = None) -> Any:
        """Retorna o valor de ``chave``, ou ``padrao`` se ela não existir.

        >>> tabela = TabelaHash()
        >>> tabela.inserir(7, "sete")
        >>> tabela.buscar(7)
        'sete'
        >>> tabela.buscar(8, "nada")
        'nada'
        """
        balde = self._balde(chave)
        posicao = self._posicao(balde, chave)
        return padrao if posicao == -1 else balde[posicao][1]

    def remover(self, chave: Hashable) -> Any:
        """Remove ``chave`` e retorna o valor que ela tinha.

        >>> tabela = TabelaHash()
        >>> tabela.inserir("x", 1)
        >>> tabela.remover("x")
        1
        >>> tabela.remover("x")
        Traceback (most recent call last):
            ...
        ValueError: chave inexistente
        """
        balde = self._balde(chave)
        posicao = self._posicao(balde, chave)
        if posicao == -1:
            raise ValueError("chave inexistente")
        valor = balde[posicao][1]
        # A ordem no balde não importa: o último par ocupa o lugar do removido.
        balde[posicao] = balde[-1]
        balde.pop()
        self._tamanho -= 1
        return valor

    def _balde(self, chave: Hashable) -> list[tuple[Any, Any]]:
        return self._baldes[hash(chave) % len(self._baldes)]

    @staticmethod
    def _posicao(balde: list[tuple[Any, Any]], chave: Hashable) -> int:
        for i, (existente, _) in enumerate(balde):
            if existente == chave:
                return i
        return -1

    def _redimensionar(self, capacidade: int) -> None:
        pares = list(self.itens())
        self._baldes = [[] for _ in range(capacidade)]
        # O resto da divisão muda com a capacidade, então cada par é realocado.
        for chave, valor in pares:
            self._balde(chave).append((chave, valor))
