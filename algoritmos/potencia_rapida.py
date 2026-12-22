"""Exponenciação rápida (exponenciação por quadrados).

Calcula ``base ** expoente`` percorrendo os bits do expoente: a cada passo a
base é elevada ao quadrado e o expoente é dividido por 2. Quando o bit atual
é 1, a base acumulada entra no resultado. Por exemplo, 3^13 = 3^8 * 3^4 * 3^1,
pois 13 é 1101 em binário.

A versão modular reduz cada produto pelo módulo, o que mantém os números
pequenos. É ela que torna viáveis algoritmos como RSA e Miller-Rabin.

Complexidade: O(log n) multiplicações, sendo n o expoente, e O(1) de memória
(sem contar o tamanho dos próprios números).
"""


def potencia_rapida(base: int | float, expoente: int) -> int | float:
    """Retorna ``base`` elevada a ``expoente``.

    Expoentes negativos usam o inverso da base e retornam ``float``. Por
    convenção, ``0 ** 0`` é 1. Lança ``ValueError`` se o expoente não for
    inteiro ou se a base for zero com expoente negativo.

    >>> potencia_rapida(2, 10)
    1024
    >>> potencia_rapida(-3, 3)
    -27
    >>> potencia_rapida(2, -2)
    0.25
    """
    if not isinstance(expoente, int):
        raise ValueError("o expoente deve ser um número inteiro")
    if expoente < 0:
        if base == 0:
            raise ValueError("zero não pode ser elevado a um expoente negativo")
        return 1 / potencia_rapida(base, -expoente)

    resultado = 1
    while expoente > 0:
        if expoente % 2 == 1:
            resultado *= base
        expoente //= 2
        if expoente > 0:
            base *= base
    return resultado


def potencia_modular(base: int, expoente: int, modulo: int) -> int:
    """Retorna ``(base ** expoente) % modulo`` sem calcular a potência inteira.

    Lança ``ValueError`` se algum argumento não for inteiro, se o expoente for
    negativo ou se o módulo não for positivo.

    >>> potencia_modular(4, 13, 497)
    445
    >>> potencia_modular(2, 100, 7)
    2
    """
    if not all(isinstance(valor, int) for valor in (base, expoente, modulo)):
        raise ValueError("base, expoente e módulo devem ser números inteiros")
    if expoente < 0:
        raise ValueError("o expoente não pode ser negativo")
    if modulo <= 0:
        raise ValueError("o módulo deve ser positivo")

    resultado = 1 % modulo
    base %= modulo
    while expoente > 0:
        if expoente % 2 == 1:
            resultado = resultado * base % modulo
        base = base * base % modulo
        expoente //= 2
    return resultado
