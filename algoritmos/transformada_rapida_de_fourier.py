"""Transformada rápida de Fourier (FFT).

A transformada discreta de Fourier (DFT) decompõe um sinal de n amostras em
suas frequências:

    X[k] = soma de x[j] * e^(-2*pi*i*j*k/n), para j de 0 a n - 1

Calculada direto pela definição, ela custa O(n²). O algoritmo de Cooley-Tukey
divide as amostras entre as de índice par e as de índice ímpar, transforma cada
metade e combina os resultados. As duas metades da saída usam os mesmos
produtos, mudando apenas o sinal, e é daí que vem a economia.

Esta versão é iterativa: primeiro reordena as amostras pela inversão dos bits
do índice e depois combina blocos de tamanho 2, 4, 8, ..., n. Por isso, a
quantidade de amostras precisa ser uma potência de 2.

Complexidade: O(n log n) de tempo, O(n) de memória.
"""

import cmath
from collections.abc import Sequence


def _transformar(valores: Sequence[complex], sinal: int) -> list[complex]:
    """Aplica a FFT sem normalizar; ``sinal`` é -1 na direta e 1 na inversa."""
    n = len(valores)
    if n == 0 or n & (n - 1) != 0:
        raise ValueError("a quantidade de valores deve ser uma potência de 2")

    resultado = [complex(valor) for valor in valores]

    # Reordena pela inversão de bits: com n = 8, o índice 001 troca com o 100.
    invertido = 0
    for i in range(1, n):
        bit = n >> 1
        while invertido & bit:
            invertido ^= bit
            bit >>= 1
        invertido |= bit
        if i < invertido:
            resultado[i], resultado[invertido] = resultado[invertido], resultado[i]

    tamanho = 2
    while tamanho <= n:
        metade = tamanho // 2
        fatores = [
            cmath.exp(sinal * 2j * cmath.pi * k / tamanho) for k in range(metade)
        ]
        for inicio in range(0, n, tamanho):
            for k in range(metade):
                par = resultado[inicio + k]
                impar = fatores[k] * resultado[inicio + k + metade]
                resultado[inicio + k] = par + impar
                resultado[inicio + k + metade] = par - impar
        tamanho *= 2
    return resultado


def fft(sinal: Sequence[complex]) -> list[complex]:
    """Retorna a transformada discreta de Fourier de ``sinal``.

    Lança ``ValueError`` se a quantidade de amostras não for potência de 2.

    >>> [round(abs(x), 6) for x in fft([1, 1, 1, 1])]
    [4.0, 0.0, 0.0, 0.0]
    >>> [round(abs(x), 6) for x in fft([1, 0, -1, 0])]
    [0.0, 2.0, 0.0, 2.0]
    """
    return _transformar(sinal, -1)


def fft_inversa(espectro: Sequence[complex]) -> list[complex]:
    """Recupera o sinal original a partir do seu ``espectro``.

    Lança ``ValueError`` se a quantidade de valores não for potência de 2.

    >>> [round(x.real, 6) for x in fft_inversa([4, 0, 0, 0])]
    [1.0, 1.0, 1.0, 1.0]
    >>> [round(x.real, 6) for x in fft_inversa(fft([1, 2, 3, 4]))]
    [1.0, 2.0, 3.0, 4.0]
    """
    n = len(espectro)
    return [valor / n for valor in _transformar(espectro, 1)]


def multiplicar_polinomios(a: Sequence[float], b: Sequence[float]) -> list[float]:
    """Multiplica dois polinômios em O(n log n) usando a FFT.

    Os coeficientes vão do termo independente ao de maior grau. O produto dos
    espectros, ponto a ponto, equivale à convolução dos coeficientes. Uma lista
    vazia representa o polinômio nulo.

    (1 + 2x)(3 + 4x) = 3 + 10x + 8x²

    >>> [round(c, 6) for c in multiplicar_polinomios([1, 2], [3, 4])]
    [3.0, 10.0, 8.0]
    >>> multiplicar_polinomios([], [1, 2])
    []
    """
    if not a or not b:
        return []
    total = len(a) + len(b) - 1
    n = 1
    while n < total:
        n *= 2
    espectro_a = fft(list(a) + [0] * (n - len(a)))
    espectro_b = fft(list(b) + [0] * (n - len(b)))
    produto = fft_inversa([x * y for x, y in zip(espectro_a, espectro_b)])
    return [valor.real for valor in produto[:total]]
