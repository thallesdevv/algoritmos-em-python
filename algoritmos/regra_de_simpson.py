"""Integração numérica (regra de Simpson).

Aproxima a integral definida de uma função, ou seja, a área sob o seu gráfico.
Divide o intervalo em um número par de partes iguais e, a cada duas partes,
troca a função pela parábola que passa pelos três pontos. A soma das áreas das
parábolas dá pesos 1, 4, 2, 4, ..., 2, 4, 1 aos valores da função.

O resultado é exato (a menos de arredondamento) para polinômios de grau até 3.
Para funções suaves, dobrar o número de partes divide o erro por cerca de 16.

Complexidade: O(n) avaliações da função para n partes, O(1) de memória.
"""

from collections.abc import Callable
from math import isfinite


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


def regra_de_simpson(
    funcao: Callable[[float], float],
    inicio: float,
    fim: float,
    partes: int = 100,
) -> float:
    """Retorna a integral aproximada de ``funcao`` entre ``inicio`` e ``fim``.

    ``partes`` é o número de subintervalos e precisa ser par e positivo. Se
    ``inicio`` for maior que ``fim``, o sinal da integral é invertido, como na
    definição matemática.

    >>> regra_de_simpson(lambda x: x * x, 0, 3, 2)
    9.0
    >>> round(regra_de_simpson(lambda x: 1 / x, 1, 2), 6)
    0.693147
    >>> regra_de_simpson(lambda x: x, 0, 1, 3)
    Traceback (most recent call last):
        ...
    ValueError: o número de partes deve ser par e positivo
    """
    if not (isfinite(inicio) and isfinite(fim)):
        raise ValueError("os limites de integração devem ser finitos")
    if partes < 2 or partes % 2 != 0:
        raise ValueError("o número de partes deve ser par e positivo")

    largura = (fim - inicio) / partes
    soma = _avaliar(funcao, inicio) + _avaliar(funcao, fim)
    for i in range(1, partes):
        # Calcular x a partir do início evita acumular erros de arredondamento.
        peso = 4 if i % 2 == 1 else 2
        soma += peso * _avaliar(funcao, inicio + i * largura)
    return soma * largura / 3
