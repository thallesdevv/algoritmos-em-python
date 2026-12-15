"""Busca binária.

Encontra a posição de um valor numa sequência ordenada, descartando metade
dos candidatos a cada passo.

Complexidade: O(log n) de tempo, O(1) de memória.
"""

from collections.abc import Sequence
from typing import Any


def busca_binaria(itens: Sequence[Any], alvo: Any) -> int:
    """Retorna o índice de ``alvo`` em ``itens`` (ordenada), ou -1 se não existir.

    >>> busca_binaria([1, 3, 5, 7, 9], 7)
    3
    >>> busca_binaria([1, 3, 5, 7, 9], 4)
    -1
    """
    inicio, fim = 0, len(itens) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if itens[meio] == alvo:
            return meio
        if itens[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1
