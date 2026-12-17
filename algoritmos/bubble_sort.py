"""Bubble sort.

Percorre a lista várias vezes comparando pares de vizinhos e trocando os que
estão fora de ordem. A cada passada, o maior item ainda desordenado "borbulha"
até o fim, então a parte final da lista já está no lugar e não precisa ser
revisitada. Se uma passada inteira não fizer nenhuma troca, a lista já está
ordenada e o algoritmo para mais cedo.

É estável (itens iguais mantêm a ordem relativa) e simples, mas lento para
listas grandes; serve bem para fins didáticos e para listas pequenas ou quase
ordenadas.

Complexidade:
- tempo: O(n²) no pior caso e no caso médio; O(n) se a lista já estiver
  ordenada, graças à parada antecipada;
- memória: O(n) nesta implementação, que devolve uma cópia ordenada
  (a ordenação em si é feita no lugar, com O(1) de memória extra).
"""

from collections.abc import Iterable
from typing import Any


def bubble_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> bubble_sort([5, 1, 4, 2, 8])
    [1, 2, 4, 5, 8]
    >>> bubble_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> bubble_sort([])
    []
    >>> bubble_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> bubble_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    resultado = list(itens)
    tamanho = len(resultado)

    for passada in range(tamanho - 1):
        houve_troca = False
        # Os últimos `passada` itens já estão na posição final.
        for i in range(tamanho - 1 - passada):
            atual, proximo = resultado[i], resultado[i + 1]
            fora_de_ordem = atual < proximo if decrescente else proximo < atual
            if fora_de_ordem:
                resultado[i], resultado[i + 1] = proximo, atual
                houve_troca = True
        if not houve_troca:
            break

    return resultado
