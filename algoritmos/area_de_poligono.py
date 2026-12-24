"""Área de polígono (fórmula do cadarço).

Calcula a área de um polígono simples, convexo ou não, a partir das coordenadas
dos vértices. Cada lado contribui com o produto vetorial x1 * y2 - x2 * y1, que
é o dobro da área com sinal do triângulo formado pelo lado e por um ponto de
referência. Somando todos os lados, as partes fora do polígono se cancelam e
sobra o dobro da área.

O sinal da soma indica o sentido em que os vértices foram dados: positivo no
anti-horário e negativo no horário, com o eixo y apontando para cima.

A referência usada aqui é o primeiro vértice, e não a origem. O resultado é o
mesmo, mas com números de ponto flutuante perde-se menos precisão quando o
polígono está longe da origem.

A fórmula não vale para polígonos cujos lados se cruzam: as regiões percorridas
em sentidos opostos se descontam. Esse caso não é detectado.

Complexidade: O(n) de tempo e O(1) de memória, para n vértices.
"""

from collections.abc import Sequence

Ponto = tuple[float, float]


def area_com_sinal(vertices: Sequence[Ponto]) -> float:
    """Retorna a área do polígono, negativa se os vértices estão no sentido horário.

    Os vértices devem estar na ordem em que aparecem no contorno, sem repetir o
    primeiro no fim. Lança ValueError se houver menos de 3 vértices.

    >>> area_com_sinal([(0, 0), (4, 0), (4, 3), (0, 3)])
    12.0
    >>> area_com_sinal([(0, 3), (4, 3), (4, 0), (0, 0)])
    -12.0
    """
    if len(vertices) < 3:
        raise ValueError("um polígono precisa de pelo menos 3 vértices")
    x0, y0 = vertices[0]
    dobro_da_area = 0
    # Os dois lados que tocam o primeiro vértice contribuem com zero.
    for i in range(1, len(vertices) - 1):
        x1, y1 = vertices[i]
        x2, y2 = vertices[i + 1]
        dobro_da_area += (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    return dobro_da_area / 2


def area_de_poligono(vertices: Sequence[Ponto]) -> float:
    """Retorna a área do polígono, qualquer que seja o sentido dos vértices.

    Lança ValueError se houver menos de 3 vértices.

    >>> area_de_poligono([(0, 0), (4, 0), (0, 3)])
    6.0
    >>> area_de_poligono([(0, 0), (0, 2), (1, 2), (1, 1), (2, 1), (2, 0)])
    3.0
    """
    return abs(area_com_sinal(vertices))
