"""Interpolação de Lagrange.

Dados n pontos com abscissas distintas, existe um único polinômio de grau
menor que n que passa por todos eles. Lagrange o escreve como uma soma
ponderada das ordenadas:

    P(x) = y_0·L_0(x) + y_1·L_1(x) + ... + y_(n-1)·L_(n-1)(x)

Cada polinômio de base L_i é o produto de (x - x_j) / (x_i - x_j) para todo
j diferente de i. Ele vale 1 em x_i e 0 nas demais abscissas, e por isso a
soma reproduz exatamente cada ponto dado.

Com muitos pontos igualmente espaçados, o polinômio pode oscilar bastante perto
das extremidades (fenômeno de Runge). Fora do intervalo dos pontos, o resultado
é uma extrapolação e tende a ser pouco confiável.

Complexidade: O(n²) de tempo, tanto para avaliar o polinômio em um valor quanto
para obter seus coeficientes; O(n) de memória.
"""

from collections.abc import Sequence
from math import isfinite


def _validar_pontos(pontos: Sequence[tuple[float, float]]) -> None:
    """Levanta ``ValueError`` se ``pontos`` não definir um único polinômio."""
    if not pontos:
        raise ValueError("é necessário pelo menos um ponto")
    if any(len(ponto) != 2 for ponto in pontos):
        raise ValueError("cada ponto deve ser um par (x, y)")
    if not all(isfinite(valor) for ponto in pontos for valor in ponto):
        raise ValueError("todos os valores devem ser finitos")
    if len({x for x, _ in pontos}) != len(pontos):
        raise ValueError("as abscissas devem ser distintas")


def interpolacao_de_lagrange(
    pontos: Sequence[tuple[float, float]], x: float
) -> float:
    """Retorna o valor em ``x`` do polinômio que passa por ``pontos``.

    Os pontos podem vir em qualquer ordem. Levanta ``ValueError`` se não houver
    pontos, se duas abscissas forem iguais ou se algum valor não for finito.

    >>> interpolacao_de_lagrange([(0, 0), (2, 4)], 1)
    2.0
    >>> interpolacao_de_lagrange([(0, 0), (1, 1), (2, 4)], 3)
    9.0
    """
    _validar_pontos(pontos)
    if not isfinite(x):
        raise ValueError("x deve ser finito")

    resultado = 0.0
    for i, (x_i, y_i) in enumerate(pontos):
        base = 1.0
        for j, (x_j, _) in enumerate(pontos):
            if j != i:
                base *= (x - x_j) / (x_i - x_j)
        resultado += y_i * base
    return resultado


def coeficientes_de_lagrange(
    pontos: Sequence[tuple[float, float]],
) -> list[float]:
    """Retorna os coeficientes do polinômio que passa por ``pontos``.

    O coeficiente de x^k fica na posição ``k``, e a lista tem um coeficiente por
    ponto. Levanta ``ValueError`` nos mesmos casos de
    ``interpolacao_de_lagrange``.

    >>> coeficientes_de_lagrange([(0, 1), (1, 3), (2, 7)])  # 1 + x + x²
    [1.0, 1.0, 1.0]
    >>> coeficientes_de_lagrange([(1, 5), (3, 9)])  # 3 + 2x
    [3.0, 2.0]
    """
    _validar_pontos(pontos)
    n = len(pontos)

    # Produto de todos os fatores (x - x_j), do termo constante ao de grau n.
    produto = [1.0]
    for x_j, _ in pontos:
        proximo = [0.0] + produto
        for k, coeficiente in enumerate(produto):
            proximo[k] -= x_j * coeficiente
        produto = proximo

    coeficientes = [0.0] * n
    for i, (x_i, y_i) in enumerate(pontos):
        denominador = 1.0
        for j, (x_j, _) in enumerate(pontos):
            if j != i:
                denominador *= x_i - x_j
        peso = y_i / denominador

        # Divisão sintética do produto por (x - x_i): sobra o numerador de L_i.
        quociente = 0.0
        for k in range(n - 1, -1, -1):
            quociente = produto[k + 1] + x_i * quociente
            coeficientes[k] += peso * quociente
    return coeficientes
