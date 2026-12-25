"""Simplificação de linha (Douglas-Peucker).

Reduz a quantidade de pontos de uma linha poligonal sem se afastar dela mais
do que uma tolerância. O algoritmo liga o primeiro ao último ponto e procura o
ponto intermediário mais distante desse segmento. Se a distância não passa da
tolerância, todos os intermediários são descartados; senão, esse ponto é
mantido e o processo se repete nas duas metades.

A distância é medida até o segmento, e não até a reta infinita, para que
linhas fechadas ou que voltam sobre si mesmas também funcionem. Uma pilha
explícita substitui a recursão, evitando o limite de recursão do Python.

Complexidade: O(n log n) de tempo quando as divisões são equilibradas e O(n²)
no pior caso; O(n) de memória.
"""

from collections.abc import Sequence
from math import hypot, isfinite

Ponto = tuple[float, float]


def distancia_ao_segmento(ponto: Ponto, inicio: Ponto, fim: Ponto) -> float:
    """Retorna a menor distância entre ``ponto`` e o segmento ``inicio``-``fim``.

    >>> distancia_ao_segmento((2, 3), (0, 0), (4, 0))
    3.0
    >>> distancia_ao_segmento((7, 4), (0, 0), (4, 0))
    5.0
    """
    dx, dy = fim[0] - inicio[0], fim[1] - inicio[1]
    comprimento_quadrado = dx * dx + dy * dy
    if comprimento_quadrado == 0:
        return hypot(ponto[0] - inicio[0], ponto[1] - inicio[1])

    # Posição da projeção do ponto no segmento: 0 é o início e 1 é o fim.
    projecao = (
        (ponto[0] - inicio[0]) * dx + (ponto[1] - inicio[1]) * dy
    ) / comprimento_quadrado
    projecao = max(0.0, min(1.0, projecao))
    return hypot(
        ponto[0] - (inicio[0] + projecao * dx),
        ponto[1] - (inicio[1] + projecao * dy),
    )


def simplificacao_de_linha(
    pontos: Sequence[Ponto], tolerancia: float
) -> list[Ponto]:
    """Retorna os pontos mantidos, na ordem original, incluindo as extremidades.

    Cada ponto descartado fica a no máximo ``tolerancia`` da linha resultante.
    Lança ``ValueError`` se a tolerância for negativa ou não for finita.

    >>> simplificacao_de_linha([(0, 0), (1, 0.1), (2, 0), (3, 5), (4, 0)], 0.5)
    [(0, 0), (2, 0), (3, 5), (4, 0)]
    >>> simplificacao_de_linha([(0, 0), (1, 1), (2, 2), (3, 3)], 0)
    [(0, 0), (3, 3)]
    >>> simplificacao_de_linha([], 1)
    []
    """
    if not isfinite(tolerancia) or tolerancia < 0:
        raise ValueError("a tolerância deve ser um número finito não negativo")
    if len(pontos) <= 2:
        return list(pontos)

    manter = [False] * len(pontos)
    manter[0] = manter[-1] = True
    trechos = [(0, len(pontos) - 1)]

    while trechos:
        inicio, fim = trechos.pop()
        maior_distancia = tolerancia
        mais_distante = -1
        for indice in range(inicio + 1, fim):
            distancia = distancia_ao_segmento(
                pontos[indice], pontos[inicio], pontos[fim]
            )
            if distancia > maior_distancia:
                maior_distancia = distancia
                mais_distante = indice

        if mais_distante != -1:
            manter[mais_distante] = True
            trechos.append((inicio, mais_distante))
            trechos.append((mais_distante, fim))

    return [ponto for ponto, mantido in zip(pontos, manter) if mantido]
