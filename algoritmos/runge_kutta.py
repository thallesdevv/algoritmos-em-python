"""Método de Runge-Kutta de quarta ordem (RK4).

Resolve numericamente uma equação diferencial ordinária y' = f(x, y) a partir
de um valor inicial y(x0) = y0. Em cada passo de tamanho h, a inclinação é
avaliada quatro vezes: uma no início (k1), duas no meio (k2 e k3) e uma no fim
do intervalo (k4). O avanço usa a média ponderada dessas inclinações:

    y(x + h) ≈ y(x) + h * (k1 + 2*k2 + 2*k3 + k4) / 6

O erro global é da ordem de h^4: ao dobrar o número de passos, o erro cai
cerca de 16 vezes, desde que f seja suave. A mesma ideia vale para sistemas de
equações, tratando y como um vetor.

Complexidade: O(n) de tempo e de memória para n passos (a trajetória inteira é
guardada). Para um sistema de d equações, são O(n * d) de tempo e de memória,
sem contar o custo de avaliar f, chamada 4 vezes por passo.
"""

import math
from collections.abc import Callable, Sequence


def runge_kutta(
    funcao: Callable[[float, float], float],
    x_inicial: float,
    y_inicial: float,
    x_final: float,
    passos: int = 100,
) -> list[tuple[float, float]]:
    """Retorna os pontos ``(x, y)`` da solução de y' = ``funcao(x, y)``.

    A lista tem ``passos + 1`` pontos, incluindo o inicial. ``x_final`` pode
    ser menor que ``x_inicial``; nesse caso a integração anda para trás.

    >>> runge_kutta(lambda x, y: 2.0, 0, 1, 2, passos=2)
    [(0.0, 1.0), (1.0, 3.0), (2.0, 5.0)]
    >>> x, y = runge_kutta(lambda x, y: y, 0, 1, 1)[-1]
    >>> round(y, 6)
    2.718282
    """
    trajetoria = runge_kutta_sistema(
        lambda x, estado: [funcao(x, estado[0])],
        x_inicial,
        [y_inicial],
        x_final,
        passos,
    )
    return [(x, estado[0]) for x, estado in trajetoria]


def runge_kutta_sistema(
    funcao: Callable[[float, list[float]], Sequence[float]],
    x_inicial: float,
    estado_inicial: Sequence[float],
    x_final: float,
    passos: int = 100,
) -> list[tuple[float, list[float]]]:
    """Resolve um sistema de equações, com ``funcao(x, estado)`` vetorial.

    ``funcao`` recebe o estado atual e devolve a derivada de cada componente.
    Uma equação de ordem maior vira um sistema: y'' = -y equivale ao estado
    [y, v] com derivadas [v, -y].

    >>> runge_kutta_sistema(lambda x, e: [1.0, -2.0], 0, [0, 4], 2, passos=1)
    [(0.0, [0.0, 4.0]), (2.0, [2.0, 0.0])]
    >>> oscilador = lambda x, e: [e[1], -e[0]]
    >>> x, (posicao, velocidade) = runge_kutta_sistema(oscilador, 0, [1, 0], 1)[-1]
    >>> round(posicao, 6), round(velocidade, 6)
    (0.540302, -0.841471)
    """
    if isinstance(passos, bool) or not isinstance(passos, int) or passos < 1:
        raise ValueError("passos deve ser um inteiro maior que zero")
    if len(estado_inicial) == 0:
        raise ValueError("o estado inicial não pode ser vazio")
    if not all(map(math.isfinite, (x_inicial, x_final, *estado_inicial))):
        raise ValueError("os valores iniciais e o x final devem ser finitos")

    def derivada(x: float, estado: list[float]) -> Sequence[float]:
        inclinacoes = funcao(x, estado)
        if len(inclinacoes) != len(estado):
            raise ValueError("a função deve devolver uma derivada por componente")
        return inclinacoes

    h = (x_final - x_inicial) / passos
    x = float(x_inicial)
    estado = [float(valor) for valor in estado_inicial]
    trajetoria = [(x, estado)]
    for passo in range(1, passos + 1):
        # O ultimo ponto e exatamente x_final, sem erro de arredondamento.
        if passo == passos:
            proximo_x = float(x_final)
        else:
            proximo_x = x_inicial + passo * h
        k1 = derivada(x, estado)
        k2 = derivada(x + h / 2, _avancar(estado, k1, h / 2))
        k3 = derivada(x + h / 2, _avancar(estado, k2, h / 2))
        k4 = derivada(proximo_x, _avancar(estado, k3, h))
        estado = [
            y + h * (a + 2 * b + 2 * c + d) / 6
            for y, a, b, c, d in zip(estado, k1, k2, k3, k4)
        ]
        x = proximo_x
        trajetoria.append((x, estado))
    return trajetoria


def _avancar(
    estado: list[float], inclinacoes: Sequence[float], distancia: float
) -> list[float]:
    """Anda ``distancia`` a partir de ``estado`` seguindo as inclinações.

    >>> _avancar([1.0, 2.0], [2.0, -4.0], 0.5)
    [2.0, 0.0]
    >>> _avancar([3.0], [5.0], 0.0)
    [3.0]
    """
    return [y + distancia * k for y, k in zip(estado, inclinacoes)]
