"""Busca ternária.

Encontra a posição de um valor numa sequência ordenada dividindo o intervalo
de busca em três partes com dois pontos de corte. A cada passo, compara o alvo
com os dois pontos e descarta dois terços (ou um terço) dos candidatos.

A mesma ideia também serve para achar o máximo de uma função unimodal (que
cresce e depois decresce) num intervalo, comparando os valores da função nos
dois pontos de corte.

Complexidade:
- busca numa sequência: O(log n) de tempo (log na base 3), O(1) de memória;
- máximo de função unimodal: O(log((fim - inicio) / precisao)) avaliações da
  função, O(1) de memória.
"""

from collections.abc import Callable, Sequence
from typing import Any


def busca_ternaria(itens: Sequence[Any], alvo: Any) -> int:
    """Retorna o índice de ``alvo`` em ``itens`` (ordenada), ou -1 se não existir.

    >>> busca_ternaria([1, 3, 5, 7, 9, 11], 9)
    4
    >>> busca_ternaria([1, 3, 5, 7, 9, 11], 4)
    -1
    >>> busca_ternaria([], 1)
    -1
    """
    inicio, fim = 0, len(itens) - 1
    while inicio <= fim:
        terco = (fim - inicio) // 3
        meio1 = inicio + terco
        meio2 = fim - terco
        if itens[meio1] == alvo:
            return meio1
        if itens[meio2] == alvo:
            return meio2
        if alvo < itens[meio1]:
            fim = meio1 - 1
        elif alvo > itens[meio2]:
            inicio = meio2 + 1
        else:
            inicio, fim = meio1 + 1, meio2 - 1
    return -1


def maximo_unimodal(
    funcao: Callable[[float], float],
    inicio: float,
    fim: float,
    precisao: float = 1e-9,
) -> float:
    """Retorna o ponto ``x`` em ``[inicio, fim]`` onde a função unimodal é máxima.

    >>> round(maximo_unimodal(lambda x: -(x - 2) ** 2, 0, 5), 6)
    2.0
    >>> round(maximo_unimodal(lambda x: -abs(x + 1), -3, 3), 6)
    -1.0
    >>> maximo_unimodal(lambda x: x, 5, 1)
    Traceback (most recent call last):
        ...
    ValueError: inicio deve ser menor ou igual a fim
    """
    if inicio > fim:
        raise ValueError("inicio deve ser menor ou igual a fim")
    if precisao <= 0:
        raise ValueError("precisao deve ser positiva")
    while fim - inicio > precisao:
        terco = (fim - inicio) / 3
        meio1 = inicio + terco
        meio2 = fim - terco
        if funcao(meio1) < funcao(meio2):
            inicio = meio1
        else:
            fim = meio2
    return (inicio + fim) / 2
