"""Ponto em polígono (lançamento de raio).

Decide se um ponto está dentro de um polígono simples, convexo ou não. A ideia
é lançar um raio horizontal a partir do ponto, para a direita, e contar quantos
lados ele cruza. Cada cruzamento troca o lado de fora pelo de dentro, ou o
contrário. Como o raio termina fora do polígono, uma contagem ímpar significa
que o ponto está dentro.

Quando o raio passa exatamente por um vértice, os dois lados que se encontram
ali poderiam ser contados errado. Para evitar isso, um lado só é cruzado se uma
ponta está estritamente acima do raio e a outra não. Essa regra também ignora
os lados horizontais.

O ponto de cruzamento não é calculado: o sinal do produto vetorial já diz de que
lado da aresta o ponto está. Sem divisões, o resultado é exato com coordenadas
inteiras. Com ponto flutuante, um ponto muito perto do contorno pode ser
classificado errado por arredondamento.

Pontos sobre o contorno são tratados à parte e contam como dentro.

Complexidade: O(n) de tempo e O(1) de memória, para n vértices.
"""

from collections.abc import Sequence

Ponto = tuple[float, float]


def _produto_vetorial(a: Ponto, b: Ponto, p: Ponto) -> float:
    """Retorna um valor positivo se ``p`` está à esquerda de quem vai de a para b.

    O valor é negativo se ``p`` está à direita e zero se os três são colineares.

    >>> _produto_vetorial((0, 0), (2, 0), (1, 1))
    2
    >>> _produto_vetorial((0, 0), (2, 0), (5, 0))
    0
    """
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def ponto_no_contorno(ponto: Ponto, vertices: Sequence[Ponto]) -> bool:
    """Retorna True se ``ponto`` está sobre um lado ou vértice do polígono.

    Lança ValueError se houver menos de 3 vértices.

    >>> ponto_no_contorno((2, 0), [(0, 0), (4, 0), (4, 3), (0, 3)])
    True
    >>> ponto_no_contorno((2, 1), [(0, 0), (4, 0), (4, 3), (0, 3)])
    False
    """
    if len(vertices) < 3:
        raise ValueError("um polígono precisa de pelo menos 3 vértices")
    x, y = ponto
    # O índice -1 faz o primeiro lado ligar o último vértice ao primeiro.
    for i in range(len(vertices)):
        a, b = vertices[i - 1], vertices[i]
        if (
            min(a[0], b[0]) <= x <= max(a[0], b[0])
            and min(a[1], b[1]) <= y <= max(a[1], b[1])
            and _produto_vetorial(a, b, ponto) == 0
        ):
            return True
    return False


def ponto_em_poligono(ponto: Ponto, vertices: Sequence[Ponto]) -> bool:
    """Retorna True se ``ponto`` está dentro do polígono ou sobre o contorno.

    Os vértices devem estar na ordem em que aparecem no contorno, em qualquer
    sentido. Lança ValueError se houver menos de 3 vértices.

    >>> ponto_em_poligono((2, 1), [(0, 0), (4, 0), (4, 3), (0, 3)])
    True
    >>> ponto_em_poligono((5, 1), [(0, 0), (4, 0), (4, 3), (0, 3)])
    False
    >>> ponto_em_poligono((2, 3), [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)])
    False
    """
    if ponto_no_contorno(ponto, vertices):
        return True
    y = ponto[1]
    dentro = False
    for i in range(len(vertices)):
        a, b = vertices[i - 1], vertices[i]
        if (a[1] > y) != (b[1] > y):
            # O cruzamento fica à direita do ponto se o ponto está à esquerda
            # de um lado que sobe ou à direita de um lado que desce.
            sobe = b[1] > a[1]
            if (_produto_vetorial(a, b, ponto) > 0) == sobe:
                dentro = not dentro
    return dentro
