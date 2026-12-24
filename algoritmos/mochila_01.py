"""Problema da mochila 0/1.

Dados itens com peso e valor e uma mochila com capacidade limitada, escolhe os
itens que somam o maior valor sem passar da capacidade. O "0/1" indica que cada
item é levado inteiro, no máximo uma vez, ou deixado para trás.

Escolher sempre o item de melhor valor por peso nem sempre dá a melhor resposta,
e testar todas as combinações custa O(2^n). A programação dinâmica resolve
subproblemas menores: o melhor valor com os primeiros i itens e capacidade c é o
maior entre

- não levar o item i: o melhor com os i - 1 anteriores e capacidade c;
- levar o item i, se ele couber: o seu valor mais o melhor com os i - 1
  anteriores e capacidade c - peso do item.

Os pesos e a capacidade devem ser inteiros, porque são usados como índices.

Complexidade, sendo n o número de itens e C a capacidade:

- ``valor_maximo``: O(n * C) de tempo, O(C) de memória.
- ``mochila_01``: O(n * C) de tempo e de memória, pois guarda a tabela inteira
  para descobrir quais itens foram escolhidos.
"""

from collections.abc import Sequence


def _validar(pesos: Sequence[int], valores: Sequence[float], capacidade: int) -> None:
    if len(pesos) != len(valores):
        raise ValueError("pesos e valores devem ter o mesmo tamanho")
    if capacidade < 0:
        raise ValueError("a capacidade não pode ser negativa")
    if any(peso < 0 for peso in pesos):
        raise ValueError("os pesos não podem ser negativos")


def valor_maximo(
    pesos: Sequence[int], valores: Sequence[float], capacidade: int
) -> float:
    """Retorna o maior valor que cabe na mochila.

    Lança ``ValueError`` se as listas tiverem tamanhos diferentes ou se houver
    peso ou capacidade negativos.

    >>> valor_maximo([1, 3, 4, 5], [1, 4, 5, 7], 7)
    9
    >>> valor_maximo([10], [100], 5)
    0
    """
    _validar(pesos, valores, capacidade)
    melhor: list[float] = [0] * (capacidade + 1)
    for peso, valor in zip(pesos, valores):
        # Da maior capacidade para a menor: assim melhor[c - peso] ainda não
        # considera o item atual, que não pode ser levado duas vezes.
        for c in range(capacidade, peso - 1, -1):
            melhor[c] = max(melhor[c], melhor[c - peso] + valor)
    return melhor[capacidade]


def mochila_01(
    pesos: Sequence[int], valores: Sequence[float], capacidade: int
) -> tuple[float, list[int]]:
    """Retorna o maior valor possível e os índices dos itens escolhidos.

    Os índices vêm em ordem crescente. Havendo mais de uma escolha ótima,
    retorna uma delas. Lança ``ValueError`` nos mesmos casos de
    ``valor_maximo``.

    >>> mochila_01([1, 3, 4, 5], [1, 4, 5, 7], 7)
    (9, [1, 2])
    >>> mochila_01([], [], 10)
    (0, [])
    >>> mochila_01([1, 2], [10], 5)
    Traceback (most recent call last):
        ...
    ValueError: pesos e valores devem ter o mesmo tamanho
    """
    _validar(pesos, valores, capacidade)
    # tabela[i][c]: melhor valor com os i primeiros itens e capacidade c.
    tabela: list[list[float]] = [[0] * (capacidade + 1)]
    for peso, valor in zip(pesos, valores):
        anterior = tabela[-1]
        atual = anterior.copy()
        for c in range(peso, capacidade + 1):
            atual[c] = max(anterior[c], anterior[c - peso] + valor)
        tabela.append(atual)

    # Do último item ao primeiro: se o valor mudou, o item foi levado.
    escolhidos = []
    restante = capacidade
    for i in range(len(pesos), 0, -1):
        if tabela[i][restante] != tabela[i - 1][restante]:
            escolhidos.append(i - 1)
            restante -= pesos[i - 1]
    escolhidos.reverse()
    return tabela[-1][capacidade], escolhidos
