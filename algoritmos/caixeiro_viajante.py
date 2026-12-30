"""Caixeiro viajante (Held-Karp).

Encontra o ciclo de menor custo que sai da cidade 0, visita cada uma das outras
exatamente uma vez e volta ao início. Em vez de testar as (n - 1)! rotas, usa
programação dinâmica: para cada conjunto de cidades visitadas e cada última
cidade, basta guardar o menor custo, pois a ordem em que as anteriores foram
visitadas não influencia o restante da viagem. Os conjuntos são representados
por máscaras de bits.

Complexidade: O(2^n * n^2) de tempo, O(2^n * n) de memória.
"""

from collections.abc import Sequence
from math import inf, isnan


def _validar(distancias: Sequence[Sequence[float]]) -> None:
    n = len(distancias)
    if n == 0:
        raise ValueError("é preciso haver pelo menos uma cidade")
    for linha in distancias:
        if len(linha) != n:
            raise ValueError("a matriz de distâncias deve ser quadrada")
        if any(isnan(valor) or valor == -inf for valor in linha):
            raise ValueError("as distâncias não podem ser NaN nem -infinito")


def caixeiro_viajante(
    distancias: Sequence[Sequence[float]],
) -> tuple[float, list[int]]:
    """Retorna o custo mínimo e a rota, que começa e termina na cidade 0.

    ``distancias[i][j]`` é o custo de ir de ``i`` a ``j``; a matriz pode ser
    assimétrica, e ``math.inf`` indica que não há caminho direto. A diagonal é
    ignorada. Se nenhum ciclo for possível, retorna ``(inf, [])``. Com uma única
    cidade não há viagem, e o resultado é ``(0, [0])``.

    >>> caixeiro_viajante([[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]])
    (80, [0, 2, 3, 1, 0])
    >>> caixeiro_viajante([[0, 1, 9], [9, 0, 2], [3, 9, 0]])
    (6, [0, 1, 2, 0])
    >>> caixeiro_viajante([[0]])
    (0, [0])
    """
    _validar(distancias)
    n = len(distancias)
    if n == 1:
        return 0, [0]

    # O bit i da máscara representa a cidade i + 1; a cidade 0 fica implícita.
    m = n - 1
    total = 1 << m
    custos: list[list[float]] = [[inf] * m for _ in range(total)]
    anteriores = [[-1] * m for _ in range(total)]
    for i in range(m):
        custos[1 << i][i] = distancias[0][i + 1]

    # Acrescentar uma cidade só aumenta a máscara, então a ordem crescente
    # garante que cada estado já está pronto quando é usado.
    for mascara in range(1, total):
        for ultima in range(m):
            custo = custos[mascara][ultima]
            if custo == inf:
                continue
            for proxima in range(m):
                if mascara & (1 << proxima):
                    continue
                nova = mascara | (1 << proxima)
                candidato = custo + distancias[ultima + 1][proxima + 1]
                if candidato < custos[nova][proxima]:
                    custos[nova][proxima] = candidato
                    anteriores[nova][proxima] = ultima

    mascara = total - 1
    melhor: float = inf
    atual = -1
    for ultima in range(m):
        candidato = custos[mascara][ultima] + distancias[ultima + 1][0]
        if candidato < melhor:
            melhor, atual = candidato, ultima
    if atual == -1:
        return inf, []

    rota = [0]
    while atual != -1:
        rota.append(atual + 1)
        mascara, atual = mascara ^ (1 << atual), anteriores[mascara][atual]
    rota.append(0)
    rota.reverse()
    return melhor, rota
