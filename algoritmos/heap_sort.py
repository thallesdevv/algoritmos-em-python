"""Heap sort.

Ordena usando um heap binário guardado no próprio vetor: o item da posição
``i`` tem os filhos nas posições ``2 * i + 1`` e ``2 * i + 2``. O algoritmo
tem duas fases:

1. constrói um heap máximo (cada pai é maior ou igual aos filhos) a partir
   da lista, afundando cada nó interno, do último até a raiz;
2. repetidamente troca a raiz, que é o maior item restante, com o último
   item da parte ainda não ordenada, encolhe essa parte em uma posição e
   afunda a nova raiz para restaurar o heap.

Ao fim, o vetor está em ordem crescente. Para a ordem decrescente, basta
usar um heap mínimo, invertendo a comparação.

Não é estável: itens iguais podem trocar de ordem relativa.

Complexidade:
- tempo: O(n log n) no melhor, no médio e no pior caso (a construção do
  heap custa O(n) e cada uma das n extrações custa O(log n));
- memória: O(n) para a cópia da entrada; a ordenação em si é feita no
  lugar, com O(1) de memória extra e sem recursão.
"""

from collections.abc import Iterable
from typing import Any


def _vem_antes(a: Any, b: Any, decrescente: bool) -> bool:
    return b < a if decrescente else a < b


def afundar(itens: list[Any], raiz: int, tamanho: int, decrescente: bool = False) -> None:
    """Afunda ``itens[raiz]`` no heap formado por ``itens[:tamanho]``.

    Supõe que as subárvores dos filhos de ``raiz`` já são heaps. No modo
    crescente o heap é máximo; com ``decrescente=True``, é mínimo.

    >>> lista = [1, 9, 8, 3, 4]
    >>> afundar(lista, 0, len(lista))
    >>> lista
    [9, 4, 8, 3, 1]
    >>> lista = [9, 1, 2]
    >>> afundar(lista, 0, 3, decrescente=True)
    >>> lista
    [1, 9, 2]
    """
    while True:
        esquerdo = 2 * raiz + 1
        if esquerdo >= tamanho:
            return
        escolhido = esquerdo
        direito = esquerdo + 1
        if direito < tamanho and _vem_antes(itens[esquerdo], itens[direito], decrescente):
            escolhido = direito
        if not _vem_antes(itens[raiz], itens[escolhido], decrescente):
            return
        itens[raiz], itens[escolhido] = itens[escolhido], itens[raiz]
        raiz = escolhido


def construir_heap(itens: list[Any], decrescente: bool = False) -> None:
    """Reorganiza ``itens`` no lugar como um heap (máximo, ou mínimo se
    ``decrescente=True``).

    >>> lista = [3, 1, 6, 5, 2, 4]
    >>> construir_heap(lista)
    >>> lista[0]
    6
    >>> lista = [3, 1, 6, 5, 2, 4]
    >>> construir_heap(lista, decrescente=True)
    >>> lista[0]
    1
    """
    for raiz in range(len(itens) // 2 - 1, -1, -1):
        afundar(itens, raiz, len(itens), decrescente)


def heap_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> heap_sort([12, 11, 13, 5, 6, 7])
    [5, 6, 7, 11, 12, 13]
    >>> heap_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> heap_sort([])
    []
    >>> heap_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> heap_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    resultado = list(itens)
    construir_heap(resultado, decrescente)
    for fim in range(len(resultado) - 1, 0, -1):
        resultado[0], resultado[fim] = resultado[fim], resultado[0]
        afundar(resultado, 0, fim, decrescente)
    return resultado
