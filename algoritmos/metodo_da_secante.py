"""Método da secante.

Encontra uma raiz de uma função a partir de duas aproximações iniciais. A cada
passo, traça a reta (secante) que passa pelos dois últimos pontos do gráfico e
usa o ponto em que ela cruza o eixo x como próxima aproximação. É parecido com
o método de Newton, mas dispensa a derivada. Ao contrário da bisseção, não
exige troca de sinal, mas também não garante que vai convergir.

Complexidade: O(k) avaliações da função em k iterações, O(1) de memória. Perto
de uma raiz simples a convergência é superlinear, de ordem 1,618 (a razão áurea).
"""

from collections.abc import Callable
from math import isfinite, ulp


def _avaliar(funcao: Callable[[float], float], x: float) -> float:
    """Calcula ``funcao(x)`` e recusa resultados infinitos ou que não são números.

    >>> _avaliar(lambda x: x + 1, 2.0)
    3.0
    >>> _avaliar(lambda x: float("inf"), 2.0)
    Traceback (most recent call last):
        ...
    ValueError: a função não tem valor finito em x = 2.0
    """
    valor = funcao(x)
    if not isfinite(valor):
        raise ValueError(f"a função não tem valor finito em x = {x}")
    return valor


def metodo_da_secante(
    funcao: Callable[[float], float],
    x0: float,
    x1: float,
    tolerancia: float = 1e-10,
    max_iteracoes: int = 100,
) -> float:
    """Retorna uma raiz de ``funcao`` partindo das aproximações ``x0`` e ``x1``.

    Para quando duas aproximações seguidas diferem em no máximo ``tolerancia``,
    respeitado o limite de precisão dos números de ponto flutuante. A raiz pode
    estar fora do intervalo entre ``x0`` e ``x1``. Lança ``ValueError`` se a
    secante ficar horizontal ou se o método não convergir.

    >>> round(metodo_da_secante(lambda x: x * x - 2, 1, 2), 6)
    1.414214
    >>> metodo_da_secante(lambda x: 2 * x - 6, 0, 1)
    3.0
    >>> metodo_da_secante(lambda x: x * x + 1, -1, 1)
    Traceback (most recent call last):
        ...
    ValueError: a secante ficou horizontal; tente outras aproximações iniciais
    """
    if not (isfinite(x0) and isfinite(x1)):
        raise ValueError("as aproximações iniciais devem ser finitas")
    if x0 == x1:
        raise ValueError("as aproximações iniciais devem ser diferentes")
    if not tolerancia > 0:
        raise ValueError("a tolerância deve ser positiva")
    if max_iteracoes < 1:
        raise ValueError("o número máximo de iterações deve ser pelo menos 1")

    anterior, atual = float(x0), float(x1)
    valor_anterior = _avaliar(funcao, anterior)
    if valor_anterior == 0:
        return anterior
    valor_atual = _avaliar(funcao, atual)

    for _ in range(max_iteracoes):
        if valor_atual == 0:
            return atual
        # Equivale a f(b) * (b - a) / (f(b) - f(a)), mas usar a razão entre os
        # valores evita overflow e underflow na subtração e no produto.
        divisor = 1 - valor_anterior / valor_atual
        if divisor == 0:
            raise ValueError(
                "a secante ficou horizontal; tente outras aproximações iniciais"
            )
        proximo = atual - (atual - anterior) / divisor
        if not isfinite(proximo):
            raise ValueError("o método divergiu; tente outras aproximações iniciais")
        # Passos de poucos ulps são só ruído de arredondamento.
        if abs(proximo - atual) <= max(tolerancia, 4 * ulp(proximo)):
            return proximo
        anterior, valor_anterior = atual, valor_atual
        atual, valor_atual = proximo, _avaliar(funcao, proximo)

    if valor_atual == 0:
        return atual
    raise ValueError(f"o método não convergiu em {max_iteracoes} iterações")
