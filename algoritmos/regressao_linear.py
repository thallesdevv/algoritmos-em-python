"""Regressão linear simples.

Encontra a reta y = a * x + b que melhor se ajusta a um conjunto de pontos,
no sentido dos mínimos quadrados: a que minimiza a soma dos quadrados das
diferenças entre os valores observados e os previstos.

Esse mínimo tem fórmula fechada, sem precisar de iterações:

    a = soma((x - media_x) * (y - media_y)) / soma((x - media_x) ** 2)
    b = media_y - a * media_x

A reta sempre passa pelo ponto médio (media_x, media_y). Se todos os valores
de x forem iguais, o denominador é zero e não existe uma reta única.

Complexidade: O(n) de tempo e O(n) de memória, para n pontos.
"""

import math
from collections.abc import Sequence


def _validar_amostras(x: Sequence[float], y: Sequence[float]) -> None:
    """Recusa amostras vazias, de tamanhos diferentes ou com valores não finitos.

    >>> _validar_amostras([1, 2], [3, 4])
    >>> _validar_amostras([1, 2], [3])
    Traceback (most recent call last):
        ...
    ValueError: x e y devem ter o mesmo tamanho
    """
    if len(x) != len(y):
        raise ValueError("x e y devem ter o mesmo tamanho")
    if len(x) == 0:
        raise ValueError("é preciso ao menos um ponto")
    if not all(math.isfinite(valor) for amostra in (x, y) for valor in amostra):
        raise ValueError("os valores devem ser números finitos")


def regressao_linear(x: Sequence[float], y: Sequence[float]) -> tuple[float, float]:
    """Retorna ``(a, b)``, a inclinação e o intercepto da reta ajustada.

    >>> regressao_linear([1, 2, 3], [3, 5, 7])
    (2.0, 1.0)
    >>> regressao_linear([0, 1, 2], [1, 0, 5])
    (2.0, 0.0)
    >>> regressao_linear([5, 5], [1, 2])
    Traceback (most recent call last):
        ...
    ValueError: x deve ter ao menos dois valores distintos
    """
    _validar_amostras(x, y)
    if min(x) == max(x):
        raise ValueError("x deve ter ao menos dois valores distintos")
    media_x = math.fsum(x) / len(x)
    media_y = math.fsum(y) / len(y)
    covariacao = math.fsum((xi - media_x) * (yi - media_y) for xi, yi in zip(x, y))
    variacao_x = math.fsum((xi - media_x) ** 2 for xi in x)
    inclinacao = covariacao / variacao_x
    return inclinacao, media_y - inclinacao * media_x


def prever(x: float, inclinacao: float, intercepto: float) -> float:
    """Retorna o valor da reta em ``x``.

    >>> prever(10, 2.0, 1.0)
    21.0
    >>> prever(0, -3, 4)
    4
    """
    return inclinacao * x + intercepto


def coeficiente_de_determinacao(
    x: Sequence[float], y: Sequence[float], inclinacao: float, intercepto: float
) -> float:
    """Retorna o R², a fração da variação de ``y`` explicada pela reta.

    Vale 1 quando a reta passa por todos os pontos e 0 quando ela não é melhor
    que prever sempre a média de ``y``. Pode ser negativo para uma reta pior
    que a média, o que não acontece com a reta de ``regressao_linear``.

    >>> coeficiente_de_determinacao([1, 2, 3], [3, 5, 7], 2, 1)
    1.0
    >>> coeficiente_de_determinacao([1, 2, 3], [3, 5, 7], 0, 5)
    0.0
    """
    _validar_amostras(x, y)
    if min(y) == max(y):
        raise ValueError("o R² não é definido quando todos os valores de y são iguais")
    media_y = math.fsum(y) / len(y)
    residuos = math.fsum(
        (yi - prever(xi, inclinacao, intercepto)) ** 2 for xi, yi in zip(x, y)
    )
    variacao_y = math.fsum((yi - media_y) ** 2 for yi in y)
    return 1 - residuos / variacao_y
