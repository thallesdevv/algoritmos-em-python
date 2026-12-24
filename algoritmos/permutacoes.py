"""Permutações.

Gera todas as ordens possíveis dos elementos de uma sequência. Usa
backtracking: preenche uma posição por vez com cada elemento ainda não usado e,
ao terminar um ramo, desfaz a escolha para tentar a próxima. Para não repetir
permutações quando há elementos iguais, cada valor é usado no máximo uma vez em
cada posição.

Inclui também o algoritmo da próxima permutação, que avança para a ordem
lexicográfica seguinte sem gerar as anteriores.

Complexidade: O(n * n!) de tempo para gerar todas as permutações de n elementos
distintos, O(n) de memória além dos resultados. A versão sem repetições compara
cada valor com os já tentados na posição, o que custa até O(n^2 * n!) de tempo e
O(n^2) de memória. A próxima permutação leva O(n) de tempo e de memória.
"""

from collections.abc import Iterator, Sequence
from typing import Any


def gerar_permutacoes(itens: Sequence[Any]) -> Iterator[list[Any]]:
    """Gera as permutações de ``itens``, tratando elementos iguais como distintos.

    A ordem segue as posições em ``itens``: se a entrada estiver ordenada, as
    permutações saem em ordem lexicográfica.

    >>> list(gerar_permutacoes([1, 2, 3]))
    [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    >>> list(gerar_permutacoes([]))
    [[]]
    """
    n = len(itens)
    atual: list[Any] = []
    usados = [False] * n

    def preencher() -> Iterator[list[Any]]:
        if len(atual) == n:
            yield atual.copy()
            return
        for i in range(n):
            if usados[i]:
                continue
            usados[i] = True
            atual.append(itens[i])
            yield from preencher()
            atual.pop()
            usados[i] = False

    yield from preencher()


def gerar_permutacoes_unicas(itens: Sequence[Any]) -> Iterator[list[Any]]:
    """Gera as permutações de ``itens`` sem repetir resultados iguais.

    >>> list(gerar_permutacoes_unicas([1, 1, 2]))
    [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    >>> ["".join(p) for p in gerar_permutacoes_unicas("aba")]
    ['aba', 'aab', 'baa']
    """
    n = len(itens)
    atual: list[Any] = []
    usados = [False] * n

    def preencher() -> Iterator[list[Any]]:
        if len(atual) == n:
            yield atual.copy()
            return
        # Lista em vez de conjunto para aceitar itens não hasheáveis.
        tentados: list[Any] = []
        for i in range(n):
            if usados[i] or itens[i] in tentados:
                continue
            tentados.append(itens[i])
            usados[i] = True
            atual.append(itens[i])
            yield from preencher()
            atual.pop()
            usados[i] = False

    yield from preencher()


def proxima_permutacao(itens: Sequence[Any]) -> list[Any] | None:
    """Retorna a permutação lexicográfica seguinte, ou None se for a última.

    Acha o último elemento menor que seu vizinho da direita (o pivô), troca-o
    pelo último elemento maior que ele e inverte o trecho após sua posição.

    >>> proxima_permutacao([1, 3, 2])
    [2, 1, 3]
    >>> proxima_permutacao([3, 2, 1]) is None
    True
    """
    resultado = list(itens)
    pivo = len(resultado) - 2
    while pivo >= 0 and not resultado[pivo] < resultado[pivo + 1]:
        pivo -= 1
    if pivo < 0:
        return None

    sucessor = len(resultado) - 1
    while not resultado[pivo] < resultado[sucessor]:
        sucessor -= 1
    resultado[pivo], resultado[sucessor] = resultado[sucessor], resultado[pivo]
    resultado[pivo + 1 :] = resultado[: pivo : -1]
    return resultado
