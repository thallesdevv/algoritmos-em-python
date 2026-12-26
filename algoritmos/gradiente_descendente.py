"""Gradiente descendente (com momento opcional).

Procura um mínimo de uma função de várias variáveis. O gradiente aponta para
onde a função mais cresce, então basta dar passos no sentido contrário:

    velocidade = momento * velocidade - taxa * gradiente(ponto)
    ponto = ponto + velocidade

A taxa de aprendizado define o tamanho do passo: pequena demais, demora a
chegar; grande demais, salta por cima do mínimo e pode divergir. O momento
reaproveita parte do passo anterior, o que acelera a descida em vales estreitos;
com momento 0 temos a versão clássica.

A busca para quando a norma do gradiente fica abaixo da tolerância. Isso indica
um ponto estacionário: em funções convexas é o mínimo global, mas nas demais
pode ser só um mínimo local (ou um ponto de sela), dependendo do início.

Complexidade, com d variáveis e k iterações: O(k * (d + g)) de tempo, em que g é
o custo de calcular o gradiente, e O(d) de memória.
"""

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass

Funcao = Callable[[list[float]], float]
Gradiente = Callable[[list[float]], Sequence[float]]


@dataclass(frozen=True)
class Resultado:
    """Ponto final, passos dados e se a tolerância foi atingida."""

    ponto: list[float]
    iteracoes: int
    convergiu: bool


def minimizar(
    gradiente: Gradiente,
    inicio: Sequence[float],
    taxa: float = 0.1,
    momento: float = 0.0,
    tolerancia: float = 1e-6,
    max_iteracoes: int = 10_000,
) -> Resultado:
    """Desce a partir de ``inicio`` seguindo o oposto de ``gradiente``.

    O mínimo de (x - 3)² + (y + 1)² está em (3, -1):

    >>> resultado = minimizar(lambda p: [2 * (p[0] - 3), 2 * (p[1] + 1)], [0, 0])
    >>> [round(valor, 3) for valor in resultado.ponto]
    [3.0, -1.0]
    >>> resultado.convergiu
    True
    >>> minimizar(lambda p: [2 * p[0]], [8], taxa=0.25, max_iteracoes=2)
    Resultado(ponto=[2.0], iteracoes=2, convergiu=False)
    >>> minimizar(lambda p: [2 * p[0]], [1], taxa=1.5)
    Traceback (most recent call last):
        ...
    ValueError: a busca divergiu: tente uma taxa menor
    """
    if not inicio:
        raise ValueError("o ponto inicial deve ter ao menos uma coordenada")
    if not all(math.isfinite(valor) for valor in inicio):
        raise ValueError("as coordenadas devem ser números finitos")
    if not (math.isfinite(taxa) and taxa > 0):
        raise ValueError("a taxa deve ser um número positivo")
    if not 0 <= momento < 1:
        raise ValueError("o momento deve estar no intervalo [0, 1)")
    if not tolerancia >= 0:
        raise ValueError("a tolerância não pode ser negativa")
    if max_iteracoes < 0:
        raise ValueError("o máximo de iterações não pode ser negativo")

    ponto = [float(valor) for valor in inicio]
    velocidade = [0.0] * len(ponto)
    iteracoes = 0
    while True:
        # A cópia impede que a função recebida altere o ponto atual.
        inclinacao = gradiente(ponto.copy())
        if len(inclinacao) != len(ponto):
            raise ValueError("o gradiente deve ter a mesma dimensão do ponto")
        norma = math.hypot(*inclinacao)
        if not math.isfinite(norma):
            raise ValueError("a busca divergiu: tente uma taxa menor")
        if norma <= tolerancia:
            return Resultado(ponto, iteracoes, True)
        if iteracoes == max_iteracoes:
            return Resultado(ponto, iteracoes, False)
        velocidade = [
            momento * v - taxa * g for v, g in zip(velocidade, inclinacao)
        ]
        ponto = [x + v for x, v in zip(ponto, velocidade)]
        iteracoes += 1


def gradiente_numerico(
    funcao: Funcao, ponto: Sequence[float], passo: float = 1e-5
) -> list[float]:
    """Aproxima o gradiente por diferenças centrais.

    Serve quando não se tem a derivada à mão ou para conferir uma já escrita.
    Avalia a função 2d vezes.

    >>> [round(g, 4) for g in gradiente_numerico(lambda p: p[0] ** 2 + 3 * p[1], [2, 5])]
    [4.0, 3.0]
    >>> gradiente_numerico(lambda p: 7.0, [1])
    [0.0]
    """
    if not (math.isfinite(passo) and passo > 0):
        raise ValueError("o passo deve ser um número positivo")
    derivadas = []
    for indice, valor in enumerate(ponto):
        frente, tras = list(ponto), list(ponto)
        frente[indice] = valor + passo
        tras[indice] = valor - passo
        derivadas.append((funcao(frente) - funcao(tras)) / (2 * passo))
    return derivadas
