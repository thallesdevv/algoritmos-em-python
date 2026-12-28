"""Filtro de Bloom.

Conjunto probabilístico que responde se um item "com certeza não está" ou
"provavelmente está" nele, gastando poucos bits por item porque não guarda os
itens em si.

O filtro é um vetor de m bits, todos em 0 no começo. Cada item é levado por k
funções de hash a k posições, e adicioná-lo liga esses bits. Na consulta, se
algum dos k bits estiver em 0, o item nunca foi adicionado. Se todos estiverem
em 1, ele provavelmente foi, mas os bits podem ter sido ligados por outros
itens: é um falso positivo. Falsos negativos não acontecem, e por isso não é
possível remover itens, já que desligar um bit poderia afetar outros.

Para n itens e taxa de falsos positivos p, os tamanhos ideais são
m = -n * ln(p) / ln(2)^2 e k = (m / n) * ln(2). Com p = 1%, são menos de 10
bits por item. As k posições saem de só dois hashes, combinados como
h1 + i * h2 (hash duplo).

Complexidade: O(k) de tempo para adicionar e consultar, além do cálculo do
hash, linear no tamanho do item. O(m) de memória, qualquer que seja o tamanho
dos itens.
"""

import hashlib
import math
from collections.abc import Iterator


class FiltroDeBloom:
    """Filtro para até ``capacidade`` itens com a ``taxa_de_erro`` desejada.

    Os itens são ``str`` ou ``bytes``; um texto equivale aos seus bytes em
    UTF-8. Passar da capacidade é permitido, mas aumenta os falsos positivos.
    Lança ``ValueError`` se a capacidade não for um inteiro positivo ou se a
    taxa não estiver entre 0 e 1, exclusive.

    >>> filtro = FiltroDeBloom(100)
    >>> filtro.adicionar("ana")
    >>> "ana" in filtro
    True
    >>> "bia" in filtro
    False
    >>> FiltroDeBloom(0)
    Traceback (most recent call last):
        ...
    ValueError: a capacidade deve ser um inteiro positivo: 0
    """

    def __init__(self, capacidade: int, taxa_de_erro: float = 0.01) -> None:
        if not isinstance(capacidade, int) or capacidade < 1:
            raise ValueError(
                f"a capacidade deve ser um inteiro positivo: {capacidade!r}"
            )
        if not 0 < taxa_de_erro < 1:
            raise ValueError(
                f"a taxa de erro deve estar entre 0 e 1: {taxa_de_erro!r}"
            )
        self.total_de_bits = math.ceil(
            -capacidade * math.log(taxa_de_erro) / math.log(2) ** 2
        )
        self.total_de_hashes = max(
            1, round(self.total_de_bits / capacidade * math.log(2))
        )
        self._bits = bytearray((self.total_de_bits + 7) // 8)

    def _posicoes(self, item: str | bytes) -> Iterator[int]:
        """Gera as posições dos bits de ``item``, uma por função de hash.

        >>> filtro = FiltroDeBloom(100)
        >>> len(list(filtro._posicoes("ana"))) == filtro.total_de_hashes
        True
        >>> list(filtro._posicoes("ana")) == list(filtro._posicoes(b"ana"))
        True
        """
        dados = item.encode("utf-8") if isinstance(item, str) else item
        # O hash() embutido não serve: para textos, muda a cada execução.
        resumo = hashlib.sha256(dados).digest()
        primeiro = int.from_bytes(resumo[:8], "big")
        # Ímpar para nunca ser zero, o que repetiria sempre a mesma posição.
        segundo = int.from_bytes(resumo[8:16], "big") | 1
        for i in range(self.total_de_hashes):
            yield (primeiro + i * segundo) % self.total_de_bits

    def adicionar(self, item: str | bytes) -> None:
        """Adiciona ``item`` ao filtro.

        >>> filtro = FiltroDeBloom(10)
        >>> filtro.adicionar("maçã")
        >>> "maçã" in filtro
        True
        >>> filtro.adicionar(b"\\x00\\xff")
        >>> b"\\x00\\xff" in filtro
        True
        """
        for posicao in self._posicoes(item):
            self._bits[posicao // 8] |= 1 << (posicao % 8)

    def __contains__(self, item: str | bytes) -> bool:
        """Indica se ``item`` provavelmente foi adicionado.

        ``False`` é sempre correto; ``True`` pode ser um falso positivo.

        >>> "ana" in FiltroDeBloom(10)
        False
        >>> filtro = FiltroDeBloom(10)
        >>> filtro.adicionar("ana")
        >>> "ana" in filtro
        True
        """
        return all(
            self._bits[posicao // 8] >> (posicao % 8) & 1
            for posicao in self._posicoes(item)
        )

    def taxa_de_erro_atual(self) -> float:
        """Estima a chance de falso positivo com os bits ligados até agora.

        Um item ausente só engana o filtro se suas k posições caírem em bits
        ligados, o que ocorre com probabilidade (bits ligados / m)^k.

        >>> filtro = FiltroDeBloom(10)
        >>> filtro.taxa_de_erro_atual()
        0.0
        >>> filtro.adicionar("ana")
        >>> 0 < filtro.taxa_de_erro_atual() < 0.01
        True
        """
        ligados = sum(byte.bit_count() for byte in self._bits)
        return (ligados / self.total_de_bits) ** self.total_de_hashes

    def uniao(self, outro: "FiltroDeBloom") -> "FiltroDeBloom":
        """Retorna um filtro novo com os itens dos dois filtros.

        Lança ``ValueError`` se eles tiverem tamanhos diferentes, pois o mesmo
        item ocuparia posições diferentes em cada um.

        >>> a, b = FiltroDeBloom(10), FiltroDeBloom(10)
        >>> a.adicionar("ana")
        >>> b.adicionar("bia")
        >>> juntos = a.uniao(b)
        >>> "ana" in juntos and "bia" in juntos
        True
        >>> a.uniao(FiltroDeBloom(20))
        Traceback (most recent call last):
            ...
        ValueError: os filtros têm tamanhos diferentes
        """
        if (self.total_de_bits, self.total_de_hashes) != (
            outro.total_de_bits,
            outro.total_de_hashes,
        ):
            raise ValueError("os filtros têm tamanhos diferentes")
        resultado = FiltroDeBloom.__new__(FiltroDeBloom)
        resultado.total_de_bits = self.total_de_bits
        resultado.total_de_hashes = self.total_de_hashes
        resultado._bits = bytearray(
            a | b for a, b in zip(self._bits, outro._bits)
        )
        return resultado
