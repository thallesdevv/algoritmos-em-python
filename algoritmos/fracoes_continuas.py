"""Frações contínuas.

Uma fração contínua escreve um número como a0 + 1/(a1 + 1/(a2 + ...)), em que
os termos a1, a2, ... são inteiros positivos. Para um racional p/q, os termos
são os quocientes do algoritmo de Euclides, então a expansão sempre termina.
Para a raiz quadrada de um inteiro que não é quadrado perfeito, a expansão é
infinita, mas periódica.

Cortar a expansão em cada termo gera os convergentes: frações que se aproximam
do número melhor do que qualquer outra com denominador menor ou igual (a partir
do segundo convergente).

Complexidade: O(log q) termos para p/q, em tempo e memória. Os convergentes de
k termos custam O(k) operações com inteiros. Para a raiz de n, o custo é
proporcional ao tamanho do período, que é O(raiz(n) * log n).
"""

from collections.abc import Sequence
from math import isqrt


def fracao_continua(numerador: int, denominador: int) -> list[int]:
    """Retorna os termos da fração contínua de ``numerador / denominador``.

    Só o primeiro termo pode ser zero ou negativo.

    >>> fracao_continua(415, 93)
    [4, 2, 6, 7]
    >>> fracao_continua(-7, 3)
    [-3, 1, 2]
    """
    if denominador == 0:
        raise ValueError("o denominador não pode ser zero")
    if denominador < 0:
        numerador, denominador = -numerador, -denominador
    termos = []
    while denominador:
        quociente, resto = divmod(numerador, denominador)
        termos.append(quociente)
        numerador, denominador = denominador, resto
    return termos


def convergentes(termos: Sequence[int]) -> list[tuple[int, int]]:
    """Retorna os convergentes como pares ``(numerador, denominador)``.

    O último par é o valor exato da fração contínua, já simplificado.

    >>> convergentes([4, 2, 6, 7])
    [(4, 1), (9, 2), (58, 13), (415, 93)]
    >>> convergentes([3, 7, 15, 1])
    [(3, 1), (22, 7), (333, 106), (355, 113)]
    """
    if not termos:
        raise ValueError("a fração contínua precisa de pelo menos um termo")
    if any(termo <= 0 for termo in termos[1:]):
        raise ValueError("os termos depois do primeiro devem ser positivos")
    resultado = []
    num_anterior, num_atual = 0, 1
    den_anterior, den_atual = 1, 0
    for termo in termos:
        num_anterior, num_atual = num_atual, termo * num_atual + num_anterior
        den_anterior, den_atual = den_atual, termo * den_atual + den_anterior
        resultado.append((num_atual, den_atual))
    return resultado


def fracao_continua_da_raiz(n: int) -> tuple[int, list[int]]:
    """Retorna a parte inteira e o período da fração contínua da raiz de ``n``.

    O período é vazio quando ``n`` é um quadrado perfeito.

    >>> fracao_continua_da_raiz(7)
    (2, [1, 1, 1, 4])
    >>> fracao_continua_da_raiz(9)
    (3, [])
    """
    if n < 0:
        raise ValueError("n não pode ser negativo")
    parte_inteira = isqrt(n)
    if parte_inteira * parte_inteira == n:
        return parte_inteira, []
    # Cada etapa representa (raiz(n) + m) / d, sempre com divisões exatas.
    # O período termina no primeiro termo igual ao dobro da parte inteira.
    periodo = []
    m, d, termo = 0, 1, parte_inteira
    while termo != 2 * parte_inteira:
        m = d * termo - m
        d = (n - m * m) // d
        termo = (parte_inteira + m) // d
        periodo.append(termo)
    return parte_inteira, periodo
