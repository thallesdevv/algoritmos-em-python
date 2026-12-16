"""Busca exponencial.

Encontra a posição de um valor numa sequência ordenada em duas fases:

1. Dobra um limite (1, 2, 4, 8, ...) até achar um item maior ou igual ao
   alvo, ou até passar do fim da sequência. Assim o alvo, se existir, está
   entre ``limite // 2`` e ``limite``.
2. Faz uma busca binária apenas nesse intervalo.

É útil quando o alvo costuma estar perto do começo ou quando a sequência é
muito grande (ou ilimitada), pois o custo depende da posição do alvo, e não
do tamanho total.

Complexidade:
- tempo: O(log i), em que i é a posição do alvo (no pior caso, O(log n));
- memória: O(1).
"""

from collections.abc import Sequence
from typing import Any


def busca_exponencial(itens: Sequence[Any], alvo: Any) -> int:
    """Retorna o índice de ``alvo`` em ``itens`` (ordenada), ou -1 se não existir.

    Com valores repetidos, retorna o índice da primeira ocorrência.

    >>> busca_exponencial([1, 3, 5, 7, 9, 11, 13], 11)
    5
    >>> busca_exponencial([1, 3, 5, 7, 9], 4)
    -1
    >>> busca_exponencial([2, 2, 2, 5], 2)
    0
    >>> busca_exponencial([], 3)
    -1
    >>> busca_exponencial([1, 2, 3], None)
    Traceback (most recent call last):
        ...
    ValueError: o alvo nao pode ser None
    """
    if alvo is None:
        raise ValueError("o alvo nao pode ser None")

    tamanho = len(itens)
    if tamanho == 0:
        return -1
    if itens[0] == alvo:
        return 0

    # Fase 1: dobra o limite até ultrapassar o alvo ou o fim da sequência.
    limite = 1
    while limite < tamanho and itens[limite] < alvo:
        limite *= 2

    # Fase 2: busca binária (primeira ocorrência) em [limite // 2, limite].
    # Todos os itens antes de limite // 2 são menores que o alvo.
    inicio = limite // 2
    fim = min(limite, tamanho - 1)
    while inicio < fim:
        meio = (inicio + fim) // 2
        if itens[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio
    if itens[inicio] == alvo:
        return inicio
    return -1
