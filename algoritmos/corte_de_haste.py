"""Corte de haste.

Dada uma haste de comprimento inteiro e o preço de venda de cada tamanho de
pedaço, encontra a forma de cortá-la que rende a maior receita. Cada tamanho
pode ser usado quantas vezes for preciso.

A melhor receita para um comprimento é obtida testando todos os tamanhos do
primeiro pedaço e somando o preço dele à melhor receita do que sobra, que já
foi calculada. Guardar o primeiro pedaço escolhido para cada comprimento
permite reconstruir os cortes no final.

Complexidade: O(n * m) de tempo e O(n) de memória, onde n é o comprimento da
haste e m é a quantidade de tamanhos com preço (no máximo n são testados).
"""

from collections.abc import Sequence


def _calcular(
    precos: Sequence[float], comprimento: int
) -> tuple[list[float], list[int]]:
    """Retorna a melhor receita e o primeiro pedaço de cada comprimento."""
    if comprimento < 0:
        raise ValueError("o comprimento não pode ser negativo")
    if comprimento > 0 and len(precos) == 0:
        raise ValueError("é preciso informar ao menos um preço")
    if any(preco < 0 for preco in precos):
        raise ValueError("os preços não podem ser negativos")

    receitas: list[float] = [0] * (comprimento + 1)
    primeiro_pedaco = [0] * (comprimento + 1)
    for tamanho in range(1, comprimento + 1):
        # Um pedaço de tamanho 1 sempre cabe, então serve de ponto de partida.
        receitas[tamanho] = precos[0] + receitas[tamanho - 1]
        primeiro_pedaco[tamanho] = 1
        for pedaco in range(2, min(tamanho, len(precos)) + 1):
            receita = precos[pedaco - 1] + receitas[tamanho - pedaco]
            if receita > receitas[tamanho]:
                receitas[tamanho] = receita
                primeiro_pedaco[tamanho] = pedaco
    return receitas, primeiro_pedaco


def receita_maxima(precos: Sequence[float], comprimento: int) -> float:
    """Retorna a maior receita possível para uma haste de ``comprimento``.

    ``precos[i]`` é o preço de um pedaço de tamanho ``i + 1``. A haste pode ser
    maior que o maior pedaço com preço. Lança ValueError se o comprimento ou
    algum preço for negativo, ou se faltarem preços para uma haste não vazia.

    >>> receita_maxima([1, 5, 8, 9], 4)
    10
    >>> receita_maxima([1, 5, 8, 9], 0)
    0
    """
    receitas, _ = _calcular(precos, comprimento)
    return receitas[comprimento]


def melhores_cortes(precos: Sequence[float], comprimento: int) -> list[int]:
    """Retorna os tamanhos dos pedaços que rendem a receita máxima.

    A soma dos tamanhos é sempre igual a ``comprimento``. Se houver empate, o
    primeiro pedaço é o menor possível. As validações são as mesmas de
    ``receita_maxima``.

    >>> melhores_cortes([1, 5, 8, 9], 4)
    [2, 2]
    >>> melhores_cortes([1, 5, 8, 9], 3)
    [3]
    """
    _, primeiro_pedaco = _calcular(precos, comprimento)
    cortes = []
    restante = comprimento
    while restante > 0:
        cortes.append(primeiro_pedaco[restante])
        restante -= primeiro_pedaco[restante]
    return cortes
