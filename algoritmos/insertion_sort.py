"""Insertion sort.

Constrói a lista ordenada um item por vez, como quem organiza cartas na mão:
a parte inicial da lista já está ordenada e, a cada passo, o próximo item é
retirado e deslizado para a esquerda até encontrar sua posição, empurrando
para a direita os itens maiores que ele.

É estável (itens iguais mantêm a ordem relativa), ordena no lugar e é muito
eficiente para listas pequenas ou quase ordenadas, por isso é usado como
etapa final de algoritmos híbridos como o Timsort e o Introsort.

Complexidade:
- tempo: O(n²) no pior caso (lista invertida) e no caso médio; O(n) se a
  lista já estiver ordenada, pois cada item é comparado só com o vizinho;
- memória: O(n) nesta implementação, que devolve uma cópia ordenada
  (a ordenação em si é feita no lugar, com O(1) de memória extra).
"""

from collections.abc import Iterable
from typing import Any


def insertion_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> insertion_sort([5, 2, 4, 6, 1, 3])
    [1, 2, 3, 4, 5, 6]
    >>> insertion_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> insertion_sort([])
    []
    >>> insertion_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> insertion_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    resultado = list(itens)

    for i in range(1, len(resultado)):
        chave = resultado[i]
        j = i - 1
        # Desloca para a direita os itens que devem vir depois da chave.
        # A comparação estrita preserva a estabilidade.
        while j >= 0 and (
            resultado[j] < chave if decrescente else chave < resultado[j]
        ):
            resultado[j + 1] = resultado[j]
            j -= 1
        resultado[j + 1] = chave

    return resultado
