"""MDC pelo algoritmo de Euclides.

O máximo divisor comum (MDC) de dois inteiros é o maior inteiro que divide
ambos. O algoritmo de Euclides usa a propriedade mdc(a, b) = mdc(b, a mod b):
troca o par pelo divisor e pelo resto até o resto ser zero, e o último divisor
não nulo é o MDC. Por convenção, mdc(0, 0) = 0 e o resultado é sempre não
negativo.

Também há a versão estendida, que além do MDC encontra inteiros x e y tais que
a * x + b * y = mdc(a, b) (identidade de Bézout), usada por exemplo para
calcular inversos modulares.

Complexidade: O(log min(|a|, |b|)) de tempo, O(1) de memória.
"""


def _validar_inteiro(valor: object, nome: str) -> None:
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError(f"{nome} deve ser um inteiro")


def mdc(a: int, b: int) -> int:
    """Retorna o máximo divisor comum de ``a`` e ``b`` (sempre >= 0).

    >>> mdc(48, 18)
    6
    >>> mdc(17, 5)
    1
    >>> mdc(-12, 8)
    4
    >>> mdc(0, 7)
    7
    """
    _validar_inteiro(a, "a")
    _validar_inteiro(b, "b")
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def mdc_estendido(a: int, b: int) -> tuple[int, int, int]:
    """Retorna ``(d, x, y)`` com ``d = mdc(a, b)`` e ``a * x + b * y == d``.

    >>> mdc_estendido(240, 46)
    (2, -9, 47)
    >>> mdc_estendido(3, 7)
    (1, -2, 1)
    >>> mdc_estendido(0, 5)
    (5, 0, 1)
    """
    _validar_inteiro(a, "a")
    _validar_inteiro(b, "b")
    resto_anterior, resto = a, b
    x_anterior, x = 1, 0
    y_anterior, y = 0, 1
    while resto != 0:
        quociente = resto_anterior // resto
        resto_anterior, resto = resto, resto_anterior - quociente * resto
        x_anterior, x = x, x_anterior - quociente * x
        y_anterior, y = y, y_anterior - quociente * y
    if resto_anterior < 0:
        resto_anterior, x_anterior, y_anterior = (
            -resto_anterior,
            -x_anterior,
            -y_anterior,
        )
    return resto_anterior, x_anterior, y_anterior
