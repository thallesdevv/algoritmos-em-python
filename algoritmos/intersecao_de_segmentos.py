"""Interseção de segmentos.

Decide se dois segmentos de reta no plano se cruzam e em que ponto. A ideia é
usar a orientação: o sinal do produto vetorial diz de que lado de uma reta um
ponto está. Os segmentos se cruzam no interior quando as pontas de cada um
ficam em lados opostos da reta que contém o outro.

Os casos restantes são aqueles em que uma ponta encosta no outro segmento, o
que inclui segmentos colineares que se sobrepõem. Para eles, basta verificar se
alguma das quatro pontas está sobre o outro segmento. Um segmento cujas pontas
são iguais é aceito e tratado como um ponto.

O teste de cruzamento não usa divisões e por isso é exato com coordenadas
inteiras. Com ponto flutuante, segmentos que mal se tocam podem ser
classificados errado por arredondamento.

Complexidade: O(1) de tempo e O(1) de memória.
"""

from math import isfinite

Ponto = tuple[float, float]
Segmento = tuple[Ponto, Ponto]


def _produto_vetorial(a: Ponto, b: Ponto, p: Ponto) -> float:
    """Retorna um valor positivo se ``p`` está à esquerda de quem vai de a para b.

    O valor é negativo se ``p`` está à direita e zero se os três são colineares.

    >>> _produto_vetorial((0, 0), (2, 0), (1, 1))
    2
    >>> _produto_vetorial((0, 0), (2, 0), (5, 0))
    0
    """
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _ponto_no_segmento(ponto: Ponto, segmento: Segmento) -> bool:
    """Retorna True se ``ponto`` está sobre ``segmento``, pontas incluídas.

    >>> _ponto_no_segmento((1, 1), ((0, 0), (2, 2)))
    True
    >>> _ponto_no_segmento((3, 3), ((0, 0), (2, 2)))
    False
    """
    a, b = segmento
    return (
        min(a[0], b[0]) <= ponto[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= ponto[1] <= max(a[1], b[1])
        and _produto_vetorial(a, b, ponto) == 0
    )


def _validar(*segmentos: Segmento) -> None:
    """Lança ValueError se alguma coordenada for infinita ou NaN.

    >>> _validar(((0, 0), (1, 1)))
    >>> _validar(((0, 0), (float("inf"), 1)))
    Traceback (most recent call last):
        ...
    ValueError: as coordenadas devem ser números finitos
    """
    for segmento in segmentos:
        for x, y in segmento:
            if not (isfinite(x) and isfinite(y)):
                raise ValueError("as coordenadas devem ser números finitos")


def segmentos_se_cruzam(primeiro: Segmento, segundo: Segmento) -> bool:
    """Retorna True se os segmentos têm pelo menos um ponto em comum.

    Encostar em uma ponta conta como cruzamento. Lança ValueError se houver
    coordenadas infinitas ou NaN.

    >>> segmentos_se_cruzam(((0, 0), (4, 4)), ((0, 4), (4, 0)))
    True
    >>> segmentos_se_cruzam(((0, 0), (2, 0)), ((2, 0), (2, 3)))
    True
    >>> segmentos_se_cruzam(((0, 0), (4, 0)), ((0, 1), (4, 1)))
    False
    """
    _validar(primeiro, segundo)
    a, b = primeiro
    c, d = segundo
    lado_a = _produto_vetorial(c, d, a)
    lado_b = _produto_vetorial(c, d, b)
    lado_c = _produto_vetorial(a, b, c)
    lado_d = _produto_vetorial(a, b, d)
    # Compara os sinais em vez de multiplicar os valores, porque o produto de
    # dois números muito pequenos pode ser arredondado para zero.
    if (lado_a < 0 < lado_b or lado_b < 0 < lado_a) and (
        lado_c < 0 < lado_d or lado_d < 0 < lado_c
    ):
        return True
    return (
        _ponto_no_segmento(a, segundo)
        or _ponto_no_segmento(b, segundo)
        or _ponto_no_segmento(c, primeiro)
        or _ponto_no_segmento(d, primeiro)
    )


def ponto_de_intersecao(primeiro: Segmento, segundo: Segmento) -> Ponto | None:
    """Retorna o único ponto em comum dos segmentos, ou None se não houver um.

    O resultado também é None quando os segmentos se sobrepõem em um trecho,
    pois aí há infinitos pontos em comum. Use ``segmentos_se_cruzam`` para
    distinguir os dois casos. Lança ValueError se houver coordenadas infinitas
    ou NaN.

    >>> ponto_de_intersecao(((0, 0), (4, 4)), ((0, 4), (4, 0)))
    (2.0, 2.0)
    >>> ponto_de_intersecao(((0, 0), (1, 1)), ((0, 4), (4, 0))) is None
    True
    >>> ponto_de_intersecao(((0, 0), (3, 0)), ((1, 0), (5, 0))) is None
    True
    """
    if not segmentos_se_cruzam(primeiro, segundo):
        return None
    a, b = primeiro
    c, d = segundo
    # Se uma ponta está sobre o outro segmento, ela já é um ponto em comum, e
    # usá-la evita o arredondamento da divisão. Duas pontas diferentes em comum
    # só acontecem quando há sobreposição.
    em_comum = {(float(p[0]), float(p[1])) for p in (a, b) if _ponto_no_segmento(p, segundo)}
    em_comum |= {(float(p[0]), float(p[1])) for p in (c, d) if _ponto_no_segmento(p, primeiro)}
    if em_comum:
        return em_comum.pop() if len(em_comum) == 1 else None
    # O cruzamento é no interior: as distâncias de a e b até a reta cd dizem em
    # que fração do caminho de a para b ele fica.
    lado_a = _produto_vetorial(c, d, a)
    lado_b = _produto_vetorial(c, d, b)
    fracao = lado_a / (lado_a - lado_b)
    return (a[0] + fracao * (b[0] - a[0]), a[1] + fracao * (b[1] - a[1]))
