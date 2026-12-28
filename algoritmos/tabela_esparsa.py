"""Tabela esparsa (mínimo em intervalo).

Responde em tempo constante qual é o menor elemento de um intervalo de uma
sequência que não muda. A linha ``k`` da tabela guarda, para cada posição, o
mínimo do bloco de tamanho ``2^k`` que começa ali. Cada linha sai da anterior,
pois um bloco é a união de dois blocos com metade do tamanho.

Na consulta, dois blocos bastam para cobrir o intervalo: um alinhado ao começo
e outro ao fim. Eles podem se sobrepor, o que não atrapalha, já que repetir um
elemento não altera o mínimo. É por isso que a mesma ideia não serve para soma.
Se os valores mudam ao longo do tempo, use uma árvore de segmentos.

Complexidade: O(n log n) de tempo e de memória para construir, O(1) por
consulta.
"""

from collections.abc import Iterable
from typing import Any


class TabelaEsparsa:
    """Mínimo em intervalo sobre uma sequência fixa.

    >>> tabela = TabelaEsparsa([5, 2, 8, 1, 9])
    >>> tabela.minimo(0, 3)
    2
    >>> tabela.minimo(2, 5)
    1
    """

    def __init__(self, valores: Iterable[Any]) -> None:
        """Constrói a tabela a partir de uma cópia de ``valores``.

        >>> len(TabelaEsparsa([4, 6, 1]))
        3
        >>> len(TabelaEsparsa([]))
        0
        """
        linha = list(valores)
        self._tamanho = len(linha)
        self._linhas = [linha]
        metade = 1
        while 2 * metade <= self._tamanho:
            anterior = self._linhas[-1]
            self._linhas.append(
                [
                    min(anterior[i], anterior[i + metade])
                    for i in range(self._tamanho - 2 * metade + 1)
                ]
            )
            metade *= 2

    def __len__(self) -> int:
        return self._tamanho

    def minimo(self, inicio: int, fim: int) -> Any:
        """Retorna o menor elemento de ``inicio`` até ``fim``, sem incluir ``fim``.

        >>> TabelaEsparsa([3, -1, 4, -1, 5]).minimo(0, 5)
        -1
        >>> TabelaEsparsa([3, 1, 4]).minimo(1, 1)
        Traceback (most recent call last):
            ...
        ValueError: intervalo invalido
        """
        if not 0 <= inicio < fim <= self._tamanho:
            raise ValueError("intervalo invalido")
        # Maior k tal que um bloco de tamanho 2^k cabe no intervalo.
        k = (fim - inicio).bit_length() - 1
        linha = self._linhas[k]
        return min(linha[inicio], linha[fim - (1 << k)])
