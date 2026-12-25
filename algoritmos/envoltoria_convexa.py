"""Envoltória convexa (cadeia monótona de Andrew).

Encontra o menor polígono convexo que contém todos os pontos dados, como um
elástico solto em volta de pregos numa tábua.

Os pontos são ordenados por x e, em caso de empate, por y. Percorrendo-os da
esquerda para a direita, monta-se a parte de baixo do contorno: antes de
incluir um ponto, descartam-se os últimos incluídos enquanto eles não formarem
uma curva para a esquerda com o novo ponto. O mesmo processo, da direita para a
esquerda, monta a parte de cima.

O sentido da curva é o sinal de um produto vetorial, sem divisões, e por isso o
resultado é exato com coordenadas inteiras. Com ponto flutuante, pontos quase
colineares podem ser classificados errado por arredondamento.

Complexidade: O(n log n) de tempo, por causa da ordenação, e O(n) de memória.
"""

from collections.abc import Iterable
from math import isfinite

Ponto = tuple[float, float]


def _produto_vetorial(a: Ponto, b: Ponto, p: Ponto) -> float:
    """Retorna um valor positivo se o caminho a, b, p faz uma curva para a esquerda.

    O valor é negativo se a curva é para a direita e zero se os três pontos são
    colineares.

    >>> _produto_vetorial((0, 0), (2, 0), (2, 1))
    2
    >>> _produto_vetorial((0, 0), (2, 0), (5, 0))
    0
    """
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _meia_envoltoria(pontos: Iterable[Ponto]) -> list[Ponto]:
    """Retorna a cadeia que só faz curvas para a esquerda, do primeiro ao último ponto.

    Os pontos devem estar ordenados, em ordem crescente ou decrescente.

    >>> _meia_envoltoria([(0, 0), (1, 1), (2, 0)])
    [(0, 0), (2, 0)]
    >>> _meia_envoltoria([(2, 0), (1, 1), (0, 0)])
    [(2, 0), (1, 1), (0, 0)]
    """
    cadeia: list[Ponto] = []
    for ponto in pontos:
        while len(cadeia) >= 2 and _produto_vetorial(cadeia[-2], cadeia[-1], ponto) <= 0:
            cadeia.pop()
        cadeia.append(ponto)
    return cadeia


def envoltoria_convexa(pontos: Iterable[Ponto]) -> list[Ponto]:
    """Retorna os vértices da envoltória convexa em sentido anti-horário.

    A lista começa no ponto mais à esquerda (o mais baixo, em caso de empate) e
    não repete o primeiro vértice no fim. Pontos repetidos contam uma vez só, e
    os que ficam no meio de um lado não são incluídos. Se todos os pontos forem
    colineares, o resultado são as duas pontas do segmento; se houver um único
    ponto distinto, é só ele; sem pontos, a lista é vazia.

    Lança ValueError se houver coordenadas infinitas ou NaN.

    >>> envoltoria_convexa([(0, 0), (4, 0), (2, 1), (4, 3), (0, 3)])
    [(0, 0), (4, 0), (4, 3), (0, 3)]
    >>> envoltoria_convexa([(1, 1), (3, 3), (2, 2)])
    [(1, 1), (3, 3)]
    >>> envoltoria_convexa([])
    []
    """
    distintos = {(x, y) for x, y in pontos}
    if not all(isfinite(x) and isfinite(y) for x, y in distintos):
        raise ValueError("as coordenadas devem ser números finitos")
    ordenados = sorted(distintos)
    if len(ordenados) <= 2:
        return ordenados
    parte_de_baixo = _meia_envoltoria(ordenados)
    parte_de_cima = _meia_envoltoria(reversed(ordenados))
    # O último ponto de cada parte é o primeiro da outra.
    return parte_de_baixo[:-1] + parte_de_cima[:-1]
