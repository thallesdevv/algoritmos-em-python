"""Busca linear.

Percorre a sequência do início ao fim, comparando cada elemento com o valor
procurado, até encontrá-lo ou esgotar os elementos. Não exige que a
sequência esteja ordenada, por isso serve para qualquer coleção indexável.

Complexidade: O(n) de tempo no pior caso, O(1) de memória.
"""

from collections.abc import Sequence
from typing import Any


def busca_linear(itens: Sequence[Any], alvo: Any) -> int:
    """Retorna o índice da primeira ocorrência de ``alvo`` em ``itens``, ou -1.

    >>> busca_linear([4, 2, 9, 7], 9)
    2
    >>> busca_linear([4, 2, 9, 7], 5)
    -1
    >>> busca_linear("banana", "n")
    2
    """
    for indice in range(len(itens)):
        if itens[indice] == alvo:
            return indice
    return -1


def busca_linear_todas(itens: Sequence[Any], alvo: Any) -> list[int]:
    """Retorna os índices de todas as ocorrências de ``alvo`` em ``itens``.

    >>> busca_linear_todas([1, 3, 1, 5, 1], 1)
    [0, 2, 4]
    >>> busca_linear_todas([1, 3, 5], 2)
    []
    """
    posicoes = []
    for indice in range(len(itens)):
        if itens[indice] == alvo:
            posicoes.append(indice)
    return posicoes
