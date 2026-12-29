"""Função totiente de Euler.

φ(n) conta quantos inteiros de 1 a n são coprimos de n, isto é, têm máximo
divisor comum 1 com n. Se p1, p2, ..., pk são os primos distintos que dividem
n, vale a fórmula do produto de Euler:

    φ(n) = n * (1 - 1/p1) * (1 - 1/p2) * ... * (1 - 1/pk)

``totiente`` descobre esses primos por divisão sucessiva e aplica cada fator só
com inteiros. ``totientes_ate`` calcula φ para todos os números até um limite
com um crivo parecido com o de Eratóstenes, o que é bem mais rápido do que
fatorar um número de cada vez.

Complexidade:
- ``totiente``: O(√n) de tempo, O(1) de memória.
- ``totientes_ate``: O(n log log n) de tempo, O(n) de memória.
"""


def totiente(n: int) -> int:
    """Retorna quantos inteiros de 1 a ``n`` são coprimos de ``n``.

    Lança ``ValueError`` se ``n`` for menor que 1.

    >>> totiente(9)
    6
    >>> totiente(13)
    12
    >>> totiente(1)
    1
    """
    if n < 1:
        raise ValueError("n deve ser um inteiro positivo")
    resultado = n
    restante = n
    divisor = 2
    while divisor * divisor <= restante:
        if restante % divisor == 0:
            while restante % divisor == 0:
                restante //= divisor
            resultado -= resultado // divisor
        divisor += 1
    if restante > 1:
        # O que sobra é um primo maior que a raiz do valor restante.
        resultado -= resultado // restante
    return resultado


def totientes_ate(limite: int) -> list[int]:
    """Retorna uma lista em que a posição ``i`` guarda φ(i), de 0 a ``limite``.

    A posição 0 existe só para alinhar os índices e vale 0. Lança
    ``ValueError`` se ``limite`` for negativo.

    >>> totientes_ate(10)
    [0, 1, 1, 2, 2, 4, 2, 6, 4, 6, 4]
    >>> totientes_ate(0)
    [0]
    """
    if limite < 0:
        raise ValueError("limite não pode ser negativo")
    valores = list(range(limite + 1))
    for candidato in range(2, limite + 1):
        # Se nenhum primo menor alterou o valor, o candidato é primo.
        if valores[candidato] == candidato:
            for multiplo in range(candidato, limite + 1, candidato):
                valores[multiplo] -= valores[multiplo] // candidato
    return valores
