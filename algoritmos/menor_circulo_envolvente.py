"""Menor círculo envolvente (algoritmo de Welzl, versão iterativa).

Encontra o círculo de menor raio que contém todos os pontos dados. Esse círculo
é único e fica determinado por dois pontos (que formam um diâmetro) ou por três
pontos da sua borda.

Os pontos são processados um a um. Se o próximo já está dentro do círculo atual,
nada muda. Se está fora, ele precisa estar na borda do novo círculo, que é então
recalculado só com os pontos anteriores. O mesmo raciocínio se repete para o
segundo e o terceiro pontos da borda.

Embaralhar os pontos antes torna os recálculos raros, seja qual for a ordem da
entrada.

Complexidade: O(n) de tempo esperado, O(n³) no pior caso, O(n) de memória.
"""

import random
from collections.abc import Sequence
from math import dist, isfinite

Ponto = tuple[float, float]
Circulo = tuple[Ponto, float]

TOLERANCIA = 1e-10


def _contem(circulo: Circulo, ponto: Ponto) -> bool:
    """Indica se ``ponto`` está dentro ou na borda, com folga de arredondamento.

    >>> _contem(((0.0, 0.0), 1.0), (1.0, 0.0))
    True
    >>> _contem(((0.0, 0.0), 1.0), (1.0, 1.0))
    False
    """
    centro, raio = circulo
    return dist(centro, ponto) <= raio * (1 + TOLERANCIA)


def _circulo_por_dois(a: Ponto, b: Ponto) -> Circulo:
    """Retorna o círculo que tem o segmento ``ab`` como diâmetro.

    >>> _circulo_por_dois((0, 0), (4, 0))
    ((2.0, 0.0), 2.0)
    >>> _circulo_por_dois((1, 1), (1, 1))
    ((1.0, 1.0), 0.0)
    """
    centro = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return centro, max(dist(centro, a), dist(centro, b))


def _circulo_por_tres(a: Ponto, b: Ponto, c: Ponto) -> Circulo:
    """Retorna o círculo que passa por ``a``, ``b`` e ``c``.

    Se os pontos forem colineares, esse círculo não existe, e o resultado é o
    que tem como diâmetro o par mais distante.

    >>> _circulo_por_tres((0, 0), (2, 0), (0, 2))
    ((1.0, 1.0), 1.4142135623730951)
    >>> _circulo_por_tres((0, 0), (1, 0), (4, 0))
    ((2.0, 0.0), 2.0)
    """
    # Coordenadas relativas a ``a`` reduzem o erro para pontos longe da origem.
    bx, by = b[0] - a[0], b[1] - a[1]
    cx, cy = c[0] - a[0], c[1] - a[1]
    determinante = 2 * (bx * cy - by * cx)
    if determinante == 0:
        pares = ((a, b), (a, c), (b, c))
        return _circulo_por_dois(*max(pares, key=lambda par: dist(*par)))

    b_quadrado = bx * bx + by * by
    c_quadrado = cx * cx + cy * cy
    centro = (
        a[0] + (cy * b_quadrado - by * c_quadrado) / determinante,
        a[1] + (bx * c_quadrado - cx * b_quadrado) / determinante,
    )
    return centro, max(dist(centro, a), dist(centro, b), dist(centro, c))


def menor_circulo_envolvente(pontos: Sequence[Ponto]) -> Circulo:
    """Retorna ``(centro, raio)`` do menor círculo que contém todos os ``pontos``.

    Lança ``ValueError`` se não houver pontos ou se alguma coordenada não for
    finita.

    >>> menor_circulo_envolvente([(0, 0), (4, 0), (2, 1)])
    ((2.0, 0.0), 2.0)
    >>> menor_circulo_envolvente([(3, 5)])
    ((3.0, 5.0), 0.0)
    >>> menor_circulo_envolvente([])
    Traceback (most recent call last):
        ...
    ValueError: é preciso pelo menos um ponto
    """
    if not pontos:
        raise ValueError("é preciso pelo menos um ponto")
    if not all(isfinite(x) and isfinite(y) for x, y in pontos):
        raise ValueError("as coordenadas devem ser números finitos")

    # Remove repetidos e embaralha com semente fixa, para o resultado ser
    # reproduzível.
    unicos = list(dict.fromkeys((float(x), float(y)) for x, y in pontos))
    random.Random(0).shuffle(unicos)

    circulo: Circulo = (unicos[0], 0.0)
    for i, p in enumerate(unicos):
        if _contem(circulo, p):
            continue
        # ``p`` está na borda do menor círculo de unicos[: i + 1].
        circulo = (p, 0.0)
        for j in range(i):
            q = unicos[j]
            if _contem(circulo, q):
                continue
            # ``p`` e ``q`` estão na borda.
            circulo = _circulo_por_dois(p, q)
            for k in range(j):
                if not _contem(circulo, unicos[k]):
                    circulo = _circulo_por_tres(p, q, unicos[k])
    return circulo
