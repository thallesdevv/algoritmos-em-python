"""Merge sort.

Algoritmo de divisão e conquista: divide a lista ao meio, ordena cada metade
recursivamente e depois intercala (faz o "merge" de) as duas metades
ordenadas em uma única lista ordenada. A intercalação percorre as duas
metades ao mesmo tempo, sempre copiando o menor dos itens da frente.

É estável: itens iguais mantêm a ordem relativa da entrada, porque na
intercalação, em caso de empate, o item da metade esquerda vem primeiro.
Seu desempenho não depende da ordem da entrada, o que o torna uma escolha
segura quando o pior caso importa.

Complexidade:
- tempo: O(n log n) em todos os casos (melhor, médio e pior), já que a
  lista é dividida em log n níveis e cada nível intercala n itens;
- memória: O(n) para as listas auxiliares da intercalação, mais
  O(log n) da pilha de recursão.
"""

from collections.abc import Iterable
from typing import Any


def intercalar(
    esquerda: list[Any], direita: list[Any], decrescente: bool = False
) -> list[Any]:
    """Intercala duas listas já ordenadas em uma nova lista ordenada.

    As duas listas devem estar ordenadas no mesmo sentido indicado por
    ``decrescente``. Em caso de empate, o item de ``esquerda`` vem primeiro.

    >>> intercalar([1, 4, 9], [2, 3, 10])
    [1, 2, 3, 4, 9, 10]
    >>> intercalar([9, 5], [7, 5, 1], decrescente=True)
    [9, 7, 5, 5, 1]
    >>> intercalar([], [1, 2])
    [1, 2]
    """
    resultado = []
    i = j = 0

    while i < len(esquerda) and j < len(direita):
        if decrescente:
            pega_direita = esquerda[i] < direita[j]
        else:
            pega_direita = direita[j] < esquerda[i]
        if pega_direita:
            resultado.append(direita[j])
            j += 1
        else:
            resultado.append(esquerda[i])
            i += 1

    # Uma das listas acabou: o que sobrou da outra já está em ordem.
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado


def _ordenar(itens: list[Any], decrescente: bool) -> list[Any]:
    if len(itens) <= 1:
        return itens[:]
    meio = len(itens) // 2
    esquerda = _ordenar(itens[:meio], decrescente)
    direita = _ordenar(itens[meio:], decrescente)
    return intercalar(esquerda, direita, decrescente)


def merge_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> merge_sort([38, 27, 43, 3, 9, 82, 10])
    [3, 9, 10, 27, 38, 43, 82]
    >>> merge_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> merge_sort([])
    []
    >>> merge_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> merge_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    return _ordenar(list(itens), decrescente)
