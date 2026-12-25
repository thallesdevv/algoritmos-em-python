"""Recorte de polígono (Sutherland-Hodgman).

Calcula a parte de um polígono que fica dentro de uma região convexa, como a
parte de um desenho que aparece dentro de uma janela.

A região convexa é a interseção dos semiplanos definidos pelos seus lados. O
algoritmo corta o polígono por um semiplano de cada vez: percorre o contorno,
mantém os vértices do lado de dentro e acrescenta o ponto de cruzamento sempre
que um lado do polígono atravessa a reta. O resultado de um corte é a entrada do
próximo.

O polígono recortado pode não ser convexo, mas a região precisa ser. Se o
recorte separar um polígono não convexo em vários pedaços, eles saem num único
contorno, ligados por lados sobrepostos à borda da região.

Complexidade: O(m * (n + m)) de tempo, para n vértices no polígono e m na
região, se o polígono for convexo. Se não for, cada corte pode aumentar o
contorno, e o custo cresce junto com ele. A memória é proporcional ao tamanho do
maior contorno intermediário.
"""

import sys
from collections.abc import Sequence
from math import isfinite

Ponto = tuple[float, float]

_TOLERANCIA = 4 * sys.float_info.epsilon


def _lado(a: Ponto, b: Ponto, p: Ponto) -> float:
    """Retorna um valor positivo se ``p`` está à esquerda da reta de ``a`` para ``b``.

    O valor é negativo à direita e zero sobre a reta, inclusive quando a
    diferença é pequena o bastante para ser só erro de arredondamento.

    >>> _lado((0, 0), (2, 0), (1, 3))
    6
    >>> _lado((0, 0), (2, 0), (5, 0))
    0
    """
    parcela_1 = (b[0] - a[0]) * (p[1] - a[1])
    parcela_2 = (b[1] - a[1]) * (p[0] - a[0])
    diferenca = parcela_1 - parcela_2
    if abs(diferenca) <= _TOLERANCIA * (abs(parcela_1) + abs(parcela_2)):
        return 0
    return diferenca


def _dobro_da_area(vertices: Sequence[Ponto]) -> float:
    """Retorna o dobro da área com sinal, positivo em sentido anti-horário.

    >>> _dobro_da_area([(0, 0), (2, 0), (2, 1), (0, 1)])
    4
    >>> _dobro_da_area([(0, 0), (1, 1), (2, 2)])
    0
    """
    return sum(
        _lado(vertices[0], vertices[i], vertices[i + 1])
        for i in range(1, len(vertices) - 1)
    )


def _cortar(vertices: Sequence[Ponto], a: Ponto, b: Ponto) -> list[Ponto]:
    """Retorna a parte do polígono à esquerda da reta de ``a`` para ``b``.

    >>> _cortar([(0, 0), (4, 0), (4, 2), (0, 2)], (0, 1), (1, 1))
    [(0.0, 1.0), (4.0, 1.0), (4, 2), (0, 2)]
    >>> _cortar([(0, 0), (4, 0), (4, 2)], (0, 5), (1, 5))
    []
    """
    lados = [_lado(a, b, vertice) for vertice in vertices]
    resultado: list[Ponto] = []
    for i, atual in enumerate(vertices):
        # Com i igual a 0, o anterior é o último vértice, o que fecha o contorno.
        anterior = vertices[i - 1]
        lado_anterior, lado_atual = lados[i - 1], lados[i]
        if lado_anterior < 0 < lado_atual or lado_atual < 0 < lado_anterior:
            fracao = lado_anterior / (lado_anterior - lado_atual)
            resultado.append((
                anterior[0] + fracao * (atual[0] - anterior[0]),
                anterior[1] + fracao * (atual[1] - anterior[1]),
            ))
        if lado_atual >= 0:
            resultado.append(atual)
    return resultado


def recorte_de_poligono(
    poligono: Sequence[Ponto], regiao: Sequence[Ponto]
) -> list[Ponto]:
    """Retorna os vértices da parte de ``poligono`` que está dentro de ``regiao``.

    Os vértices dos dois devem estar na ordem do contorno, em qualquer sentido,
    sem repetir o primeiro no fim. O resultado mantém o sentido do polígono e é
    uma lista vazia se não houver área em comum, mesmo que as figuras se toquem.

    Lança ValueError se algum dos dois tiver menos de 3 vértices ou coordenadas
    infinitas ou NaN, ou se a região não for convexa ou tiver área nula.

    >>> recorte_de_poligono([(1, 1), (5, 1), (5, 2), (1, 2)], [(0, 0), (3, 0), (3, 3), (0, 3)])
    [(1, 1), (3.0, 1.0), (3.0, 2.0), (1, 2)]
    >>> recorte_de_poligono([(7, 7), (8, 7), (8, 8)], [(0, 0), (3, 0), (3, 3), (0, 3)])
    []
    """
    for vertices in (poligono, regiao):
        if len(vertices) < 3:
            raise ValueError("um polígono precisa de pelo menos 3 vértices")
        if not all(isfinite(x) and isfinite(y) for x, y in vertices):
            raise ValueError("as coordenadas precisam ser números finitos")

    area_da_regiao = _dobro_da_area(regiao)
    if area_da_regiao == 0:
        raise ValueError("a região precisa ter área diferente de zero")
    # Em sentido anti-horário, o lado de dentro é sempre o esquerdo.
    janela = list(regiao) if area_da_regiao > 0 else list(reversed(regiao))
    arestas = [(janela[i - 1], janela[i]) for i in range(len(janela))]
    # Comparar só vértices vizinhos deixaria passar estrelas de lados cruzados.
    if any(_lado(a, b, vertice) < 0 for a, b in arestas for vertice in janela):
        raise ValueError("a região precisa ser convexa")

    resultado = list(poligono)
    for a, b in arestas:
        resultado = _cortar(resultado, a, b)

    # Figuras que só se tocam deixam um ponto ou um segmento, sem área.
    if len(resultado) < 3 or _dobro_da_area(resultado) == 0:
        return []
    return resultado
