"""Shell sort.

Generalização do insertion sort proposta por Donald Shell em 1959. Em vez de
comparar só vizinhos, o algoritmo primeiro ordena por inserção os itens que
estão a uma distância ``h`` (o "gap") uns dos outros, depois repete com
distâncias cada vez menores, até ``h = 1``, que é um insertion sort comum.

As passadas com gaps grandes movem rapidamente os itens que estão longe da
sua posição final; quando chega a vez do gap 1, a lista já está quase
ordenada e o insertion sort termina com poucas trocas.

Esta implementação usa a sequência de gaps de Marcin Ciura
(1, 4, 10, 23, 57, 132, 301, 701), estendida multiplicando o último termo
por 2,25 para listas maiores. Na prática ela é uma das sequências mais
eficientes conhecidas.

O Shell sort ordena no lugar, mas não é estável: itens iguais podem trocar de
ordem relativa durante as passadas com gaps grandes.

Complexidade:
- tempo: depende da sequência de gaps; com a de Ciura não há fórmula
  fechada provada, mas o desempenho observado fica perto de O(n^1,3). O pior
  caso é limitado por O(n²); para uma lista já ordenada é O(n log n);
- memória: O(n) nesta implementação, que devolve uma cópia ordenada
  (a ordenação em si é feita no lugar, com O(1) de memória extra além da
  lista de gaps, que tem O(log n) termos).
"""

from collections.abc import Iterable
from typing import Any

GAPS_CIURA = (1, 4, 10, 23, 57, 132, 301, 701)


def gerar_gaps(tamanho: int) -> list[int]:
    """Retorna, em ordem decrescente, os gaps usados para ``tamanho`` itens.

    Inclui apenas gaps menores que ``tamanho``; o último é sempre 1 quando
    há pelo menos dois itens.

    >>> gerar_gaps(20)
    [10, 4, 1]
    >>> gerar_gaps(1)
    []
    >>> gerar_gaps(2000)
    [1577, 701, 301, 132, 57, 23, 10, 4, 1]
    >>> gerar_gaps(-1)
    Traceback (most recent call last):
        ...
    ValueError: tamanho nao pode ser negativo
    """
    if tamanho < 0:
        raise ValueError("tamanho nao pode ser negativo")

    gaps = [gap for gap in GAPS_CIURA if gap < tamanho]
    if len(gaps) == len(GAPS_CIURA):
        proximo = int(gaps[-1] * 2.25)
        while proximo < tamanho:
            gaps.append(proximo)
            proximo = int(proximo * 2.25)

    if tamanho < 2:
        return []
    gaps.reverse()
    return gaps


def shell_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> shell_sort([23, 4, 42, 15, 8, 16])
    [4, 8, 15, 16, 23, 42]
    >>> shell_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> shell_sort([])
    []
    >>> shell_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> shell_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    resultado = list(itens)

    for gap in gerar_gaps(len(resultado)):
        # Insertion sort com passo ``gap``: cada sublista formada pelos itens
        # i, i - gap, i - 2*gap, ... fica ordenada.
        for i in range(gap, len(resultado)):
            chave = resultado[i]
            j = i
            while j >= gap and (
                resultado[j - gap] < chave
                if decrescente
                else chave < resultado[j - gap]
            ):
                resultado[j] = resultado[j - gap]
                j -= gap
            resultado[j] = chave

    return resultado
