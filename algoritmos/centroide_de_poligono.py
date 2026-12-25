"""Centroide de polígono.

Calcula o centro de massa de um polígono simples, convexo ou não, supondo que a
massa esteja distribuída por igual na área. É o ponto em que uma chapa com esse
formato ficaria em equilíbrio.

O polígono é decomposto em triângulos com um vértice em comum, usado como
referência. O centroide de um triângulo é a média dos seus três vértices, e o do
polígono é a média dos centroides dos triângulos, com peso igual à área com
sinal de cada um. Os sinais fazem as partes de fora do polígono se cancelarem.

Não é o mesmo que a média dos vértices, que muda quando se acrescenta um vértice
no meio de um lado. Em polígonos não convexos, o centroide pode ficar fora da
figura.

A fórmula não vale para polígonos cujos lados se cruzam. Esse caso não é
detectado.

Complexidade: O(n) de tempo e O(1) de memória, para n vértices.
"""

import sys
from collections.abc import Sequence
from math import isfinite

Ponto = tuple[float, float]


def centroide_de_poligono(vertices: Sequence[Ponto]) -> Ponto:
    """Retorna o centroide do polígono, qualquer que seja o sentido dos vértices.

    Os vértices devem estar na ordem em que aparecem no contorno, sem repetir o
    primeiro no fim. Lança ValueError se houver menos de 3 vértices, se alguma
    coordenada for infinita ou NaN, ou se a área for nula, a menos do erro de
    arredondamento.

    >>> centroide_de_poligono([(0, 0), (4, 0), (4, 2), (0, 2)])
    (2.0, 1.0)
    >>> centroide_de_poligono([(0, 0), (6, 0), (0, 3)])
    (2.0, 1.0)
    """
    if len(vertices) < 3:
        raise ValueError("um polígono precisa de pelo menos 3 vértices")
    if not all(isfinite(x) and isfinite(y) for x, y in vertices):
        raise ValueError("as coordenadas precisam ser números finitos")

    x0, y0 = vertices[0]
    dobro_da_area = 0
    soma_x = soma_y = 0
    soma_dos_modulos = 0
    for i in range(1, len(vertices) - 1):
        # Coordenadas relativas ao primeiro vértice, para perder menos precisão
        # quando o polígono está longe da origem.
        x1, y1 = vertices[i][0] - x0, vertices[i][1] - y0
        x2, y2 = vertices[i + 1][0] - x0, vertices[i + 1][1] - y0
        peso = x1 * y2 - x2 * y1
        dobro_da_area += peso
        soma_x += (x1 + x2) * peso
        soma_y += (y1 + y2) * peso
        soma_dos_modulos += abs(x1 * y2) + abs(x2 * y1)

    # Com ponto flutuante, vértices alinhados podem somar um resíduo minúsculo.
    if abs(dobro_da_area) <= 4 * sys.float_info.epsilon * soma_dos_modulos:
        raise ValueError("o polígono precisa ter área diferente de zero")
    # O 3 vem da média dos vértices do triângulo; o vértice de referência é zero.
    return x0 + soma_x / (3 * dobro_da_area), y0 + soma_y / (3 * dobro_da_area)
