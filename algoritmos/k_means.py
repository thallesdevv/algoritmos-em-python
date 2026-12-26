"""Agrupamento k-means.

Divide pontos em k grupos sem precisar de rótulos. Depois de escolher k
centroides iniciais, o algoritmo de Lloyd repete dois passos até estabilizar:

1. atribui cada ponto ao centroide mais próximo;
2. move cada centroide para a média dos pontos do seu grupo.

Cada passo nunca aumenta a inércia (soma dos quadrados das distâncias de cada
ponto ao seu centroide), mas o resultado pode ser um mínimo apenas local. Para
reduzir esse risco, os centroides iniciais são sorteados com o k-means++, que
favorece pontos distantes dos centroides já escolhidos.

Complexidade: O(i * n * k * d) de tempo e O(n + k * d) de memória além da
entrada, para n pontos de d dimensões e i iterações.
"""

import math
import random
from collections.abc import Sequence

Ponto = tuple[float, ...]


def _distancia_quadrada(a: Sequence[float], b: Sequence[float]) -> float:
    """Retorna o quadrado da distância euclidiana entre dois pontos.

    >>> _distancia_quadrada((0, 0), (3, 4))
    25
    >>> _distancia_quadrada((1,), (1,))
    0
    """
    return sum((x - y) ** 2 for x, y in zip(a, b))


def _validar_pontos(pontos: Sequence[Sequence[float]]) -> list[Ponto]:
    """Converte os pontos em tuplas, recusando entradas inválidas.

    >>> _validar_pontos([[1, 2], [3, 4]])
    [(1, 2), (3, 4)]
    >>> _validar_pontos([[1, 2], [3]])
    Traceback (most recent call last):
        ...
    ValueError: todos os pontos devem ter a mesma dimensão
    """
    validados = [tuple(ponto) for ponto in pontos]
    if not validados:
        raise ValueError("é preciso ao menos um ponto")
    dimensao = len(validados[0])
    if dimensao == 0:
        raise ValueError("os pontos devem ter ao menos uma coordenada")
    if any(len(ponto) != dimensao for ponto in validados):
        raise ValueError("todos os pontos devem ter a mesma dimensão")
    if not all(math.isfinite(x) for ponto in validados for x in ponto):
        raise ValueError("as coordenadas devem ser números finitos")
    return validados


def _centroides_iniciais(
    pontos: Sequence[Ponto], k: int, gerador: random.Random
) -> list[Ponto]:
    """Sorteia k pontos distintos como centroides, pelo método k-means++.

    A chance de um ponto ser sorteado é proporcional ao quadrado da distância
    até o centroide mais próximo entre os já escolhidos.

    >>> _centroides_iniciais([(5, 5)], 1, random.Random(0))
    [(5, 5)]
    >>> sorted(_centroides_iniciais([(1,), (1,), (9,)], 2, random.Random(0)))
    [(1,), (9,)]
    """
    centroides = [gerador.choice(pontos)]
    distancias = [_distancia_quadrada(ponto, centroides[0]) for ponto in pontos]
    while len(centroides) < k:
        novo = gerador.choices(pontos, weights=distancias)[0]
        centroides.append(novo)
        distancias = [
            min(distancia, _distancia_quadrada(ponto, novo))
            for ponto, distancia in zip(pontos, distancias)
        ]
    return centroides


def grupo_mais_proximo(
    ponto: Sequence[float], centroides: Sequence[Sequence[float]]
) -> int:
    """Retorna o índice do centroide mais próximo; no empate, o menor índice.

    Também serve para classificar um ponto novo depois do agrupamento.

    >>> grupo_mais_proximo((8, 8), [(0, 0), (10, 10)])
    1
    >>> grupo_mais_proximo((5,), [(0,), (10,)])
    0
    """
    if not centroides:
        raise ValueError("é preciso ao menos um centroide")
    if any(len(centroide) != len(ponto) for centroide in centroides):
        raise ValueError("ponto e centroides devem ter a mesma dimensão")
    return min(
        range(len(centroides)),
        key=lambda indice: _distancia_quadrada(ponto, centroides[indice]),
    )


def _recalcular_centroides(
    pontos: Sequence[Ponto], grupos: Sequence[int], anteriores: Sequence[Ponto]
) -> list[Ponto]:
    """Retorna a média de cada grupo; um grupo vazio mantém o centroide anterior.

    >>> _recalcular_centroides([(0, 0), (2, 4)], [0, 0], [(0, 0)])
    [(1.0, 2.0)]
    >>> _recalcular_centroides([(1,), (3,)], [0, 0], [(1,), (9,)])
    [(2.0,), (9,)]
    """
    somas = [[0.0] * len(centroide) for centroide in anteriores]
    tamanhos = [0] * len(anteriores)
    for ponto, grupo in zip(pontos, grupos):
        tamanhos[grupo] += 1
        for eixo, valor in enumerate(ponto):
            somas[grupo][eixo] += valor
    return [
        tuple(total / tamanho for total in soma) if tamanho else anterior
        for soma, tamanho, anterior in zip(somas, tamanhos, anteriores)
    ]


def k_means(
    pontos: Sequence[Sequence[float]],
    k: int,
    max_iteracoes: int = 100,
    semente: int = 0,
) -> tuple[list[int], list[Ponto]]:
    """Agrupa ``pontos`` em ``k`` grupos e retorna ``(grupos, centroides)``.

    ``grupos[i]`` é o índice, em ``centroides``, do grupo de ``pontos[i]``. A
    numeração dos grupos é arbitrária, mas a mesma ``semente`` sempre produz o
    mesmo resultado.

    >>> grupos, centroides = k_means([(0, 0), (0, 2), (10, 10), (10, 12)], 2)
    >>> sorted(centroides)
    [(0.0, 1.0), (10.0, 11.0)]
    >>> grupos[0] == grupos[1] != grupos[2] == grupos[3]
    True
    >>> k_means([(1,), (2,), (6,)], 1)
    ([0, 0, 0], [(3.0,)])
    """
    validados = _validar_pontos(pontos)
    if k < 1:
        raise ValueError("k deve ser positivo")
    if k > len(set(validados)):
        raise ValueError("k não pode ser maior que o número de pontos distintos")
    if max_iteracoes < 1:
        raise ValueError("max_iteracoes deve ser positivo")

    centroides = _centroides_iniciais(validados, k, random.Random(semente))
    grupos = [grupo_mais_proximo(ponto, centroides) for ponto in validados]
    for _ in range(max_iteracoes):
        centroides = _recalcular_centroides(validados, grupos, centroides)
        novos_grupos = [grupo_mais_proximo(ponto, centroides) for ponto in validados]
        if novos_grupos == grupos:
            break
        grupos = novos_grupos
    return grupos, centroides


def inercia(
    pontos: Sequence[Sequence[float]],
    grupos: Sequence[int],
    centroides: Sequence[Sequence[float]],
) -> float:
    """Soma os quadrados das distâncias de cada ponto ao centroide do seu grupo.

    Quanto menor, mais compactos os grupos. Comparar a inércia para vários
    valores de k ajuda a escolher k (método do cotovelo).

    >>> inercia([(0,), (2,), (9,)], [0, 0, 1], [(1,), (9,)])
    2
    >>> inercia([(3, 4)], [0], [(0, 0)])
    25
    """
    if len(pontos) != len(grupos):
        raise ValueError("pontos e grupos devem ter o mesmo tamanho")
    return sum(
        _distancia_quadrada(ponto, centroides[grupo])
        for ponto, grupo in zip(pontos, grupos)
    )
