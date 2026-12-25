"""Par de pontos mais próximo (divisão e conquista).

Encontra, entre vários pontos do plano, os dois que estão mais perto um do
outro, sem comparar todos os pares.

Os pontos são ordenados por x e divididos ao meio por uma reta vertical. O par
mais próximo está inteiro na metade esquerda, inteiro na direita ou tem um
ponto de cada lado. Os dois primeiros casos são resolvidos por recursão e dão
uma distância d. No terceiro, só interessam os pontos a menos de d da reta: em
ordem de y, cada um precisa ser comparado apenas com os poucos vizinhos cuja
diferença de altura é menor que d. Como pontos do mesmo lado estão a pelo menos
d uns dos outros, o número desses vizinhos é limitado por uma constante.

As comparações usam o quadrado da distância, sem raiz, e por isso o resultado é
exato com coordenadas inteiras. Com ponto flutuante há arredondamento, e
diferenças de magnitude extrema (acima de cerca de 1e154) causam OverflowError ao
serem elevadas ao quadrado.

Complexidade: O(n log n) de tempo e O(n) de memória.
"""

from collections.abc import Iterable
from heapq import merge
from math import isfinite

Ponto = tuple[float, float]
Par = tuple[Ponto, Ponto]


def _distancia_ao_quadrado(a: Ponto, b: Ponto) -> float:
    """Retorna o quadrado da distância entre ``a`` e ``b``.

    >>> _distancia_ao_quadrado((0, 0), (3, 4))
    25
    >>> _distancia_ao_quadrado((1, 1), (1, 1))
    0
    """
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def _resolver(pontos: list[Ponto]) -> tuple[float, Par, list[Ponto]]:
    """Resolve o problema para dois ou mais pontos já ordenados por x.

    Retorna o quadrado da menor distância, o par e os pontos ordenados por y.

    >>> _resolver([(0, 5), (3, 1)])
    (25, ((0, 5), (3, 1)), [(3, 1), (0, 5)])
    >>> _resolver([(0, 2), (1, 0), (9, 1)])
    (5, ((0, 2), (1, 0)), [(1, 0), (9, 1), (0, 2)])
    """
    if len(pontos) <= 3:
        pares = [(a, b) for i, a in enumerate(pontos) for b in pontos[i + 1 :]]
        par = min(pares, key=lambda candidato: _distancia_ao_quadrado(*candidato))
        return _distancia_ao_quadrado(*par), par, sorted(pontos, key=lambda p: p[1])

    meio = len(pontos) // 2
    x_da_reta = pontos[meio][0]
    menor, par, esquerda = _resolver(pontos[:meio])
    menor_direita, par_direita, direita = _resolver(pontos[meio:])
    if menor_direita < menor:
        menor, par = menor_direita, par_direita

    por_y = list(merge(esquerda, direita, key=lambda p: p[1]))
    faixa = [p for p in por_y if (p[0] - x_da_reta) ** 2 < menor]
    for i, a in enumerate(faixa):
        for j in range(i + 1, len(faixa)):
            b = faixa[j]
            if (b[1] - a[1]) ** 2 >= menor:
                break
            distancia = _distancia_ao_quadrado(a, b)
            if distancia < menor:
                menor, par = distancia, (a, b)
    return menor, par, por_y


def par_de_pontos_mais_proximo(pontos: Iterable[Ponto]) -> Par:
    """Retorna os dois pontos mais próximos entre si.

    O ponto mais à esquerda vem primeiro (o mais baixo, em caso de empate). Um
    ponto repetido forma um par com a sua cópia, a distância zero. Se vários
    pares tiverem a menor distância, retorna um deles.

    Lança ValueError se houver menos de dois pontos ou coordenadas infinitas ou
    NaN.

    >>> par_de_pontos_mais_proximo([(0, 0), (10, 10), (5, 5), (6, 5), (0, 9)])
    ((5, 5), (6, 5))
    >>> par_de_pontos_mais_proximo([(3, 4), (0, 0)])
    ((0, 0), (3, 4))
    >>> par_de_pontos_mais_proximo([(1, 2), (7, 7), (1, 2)])
    ((1, 2), (1, 2))
    """
    ordenados = [(x, y) for x, y in pontos]
    if len(ordenados) < 2:
        raise ValueError("são necessários pelo menos dois pontos")
    if not all(isfinite(x) and isfinite(y) for x, y in ordenados):
        raise ValueError("as coordenadas devem ser números finitos")
    ordenados.sort()
    _, (a, b), _ = _resolver(ordenados)
    return (a, b) if a <= b else (b, a)
