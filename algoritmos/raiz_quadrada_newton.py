"""Raiz quadrada pelo método de Newton.

Calcular a raiz de ``n`` equivale a achar o zero de ``f(x) = x² - n``. A partir
de um chute ``x``, o método de Newton segue a reta tangente a ``f`` e chega à
fórmula ``x = (x + n / x) / 2``: a média entre o chute e ``n / x``. Como um dos
dois está acima da raiz e o outro abaixo, a média fica mais perto dela.

Começando acima da raiz, os chutes só diminuem. Quando param de diminuir, a
precisão disponível se esgotou e o resultado está pronto.

Complexidade: O(|log n|) passos para aproximar a ordem de grandeza da raiz e,
perto dela, O(log p) passos para p dígitos corretos, pois a quantidade de
dígitos corretos praticamente dobra a cada passo. A versão inteira já começa na
ordem de grandeza certa. O(1) de memória.
"""

import math


def raiz_quadrada(numero: float) -> float:
    """Retorna a raiz quadrada aproximada de ``numero``.

    Lança ``ValueError`` se ``numero`` for negativo, infinito ou NaN.

    >>> raiz_quadrada(25)
    5.0
    >>> raiz_quadrada(0.25)
    0.5
    >>> round(raiz_quadrada(2), 6)
    1.414214
    """
    if not math.isfinite(numero):
        raise ValueError("o número deve ser finito")
    if numero < 0:
        raise ValueError("o número não pode ser negativo")
    if numero == 0:
        return 0.0

    # Para numero < 1 a raiz é maior que o próprio número, mas não passa de 1.
    estimativa = max(1.0, float(numero))
    while True:
        proxima = (estimativa + numero / estimativa) / 2
        if proxima >= estimativa:
            return estimativa
        estimativa = proxima


def raiz_quadrada_inteira(numero: int) -> int:
    """Retorna o maior inteiro cujo quadrado não passa de ``numero``.

    Usa só aritmética inteira, então é exata para números de qualquer tamanho.
    Lança ``ValueError`` se ``numero`` for negativo.

    >>> raiz_quadrada_inteira(16)
    4
    >>> raiz_quadrada_inteira(17)
    4
    >>> raiz_quadrada_inteira(10**40)
    100000000000000000000
    """
    if numero < 0:
        raise ValueError("o número não pode ser negativo")
    if numero == 0:
        return 0

    # Potência de 2 que com certeza é maior que a raiz.
    estimativa = 1 << ((numero.bit_length() + 1) // 2)
    while True:
        proxima = (estimativa + numero // estimativa) // 2
        if proxima >= estimativa:
            return estimativa
        estimativa = proxima
