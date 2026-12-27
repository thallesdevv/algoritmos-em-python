"""Método da bisseção.

Encontra uma raiz de uma função contínua num intervalo em cujos extremos ela
tem sinais opostos. Pelo teorema do valor intermediário, existe uma raiz ali
dentro. A cada passo o intervalo é dividido ao meio e fica só a metade em que
a troca de sinal continua acontecendo.

Complexidade: O(log((b - a) / tolerancia)) avaliações da função, O(1) de memória.
"""

from collections.abc import Callable
from math import isfinite, isnan


def _avaliar(funcao: Callable[[float], float], x: float) -> float:
    """Calcula ``funcao(x)`` e recusa resultados que não são números.

    >>> _avaliar(lambda x: x + 1, 2.0)
    3.0
    >>> _avaliar(lambda x: float("nan"), 2.0)
    Traceback (most recent call last):
        ...
    ValueError: a função não está definida em x = 2.0
    """
    valor = funcao(x)
    if isnan(valor):
        raise ValueError(f"a função não está definida em x = {x}")
    return valor


def bissecao(
    funcao: Callable[[float], float],
    a: float,
    b: float,
    tolerancia: float = 1e-10,
) -> float:
    """Retorna uma raiz de ``funcao`` no intervalo [a, b].

    A função deve ser contínua no intervalo, e ``funcao(a)`` e ``funcao(b)``
    devem ter sinais opostos (ou um dos extremos já ser raiz). O erro do
    resultado é de no máximo ``tolerancia``, respeitado o limite de precisão
    dos números de ponto flutuante.

    >>> round(bissecao(lambda x: x * x - 2, 0, 2), 6)
    1.414214
    >>> bissecao(lambda x: x - 3, 3, 10)
    3.0
    >>> bissecao(lambda x: x * x + 1, -1, 1)
    Traceback (most recent call last):
        ...
    ValueError: a função deve ter sinais opostos nos extremos do intervalo
    """
    if not (isfinite(a) and isfinite(b)):
        raise ValueError("os extremos do intervalo devem ser finitos")
    if a > b:
        raise ValueError("o início do intervalo não pode ser maior que o fim")
    if not tolerancia > 0:
        raise ValueError("a tolerância deve ser positiva")

    inicio, fim = float(a), float(b)
    valor_inicio = _avaliar(funcao, inicio)
    valor_fim = _avaliar(funcao, fim)
    if valor_inicio == 0:
        return inicio
    if valor_fim == 0:
        return fim
    # Comparar os sinais evita o underflow de multiplicar valores muito pequenos.
    if (valor_inicio > 0) == (valor_fim > 0):
        raise ValueError("a função deve ter sinais opostos nos extremos do intervalo")

    while True:
        # Dividir antes de somar evita overflow em intervalos enormes.
        meio = inicio / 2 + fim / 2
        # O ponto médio está a no máximo meio intervalo da raiz.
        if fim / 2 - inicio / 2 <= tolerancia:
            return meio
        # Não há mais números representáveis entre os extremos.
        if meio <= inicio or meio >= fim:
            return meio
        valor_meio = _avaliar(funcao, meio)
        if valor_meio == 0:
            return meio
        if (valor_meio > 0) == (valor_inicio > 0):
            inicio = meio
        else:
            fim = meio
