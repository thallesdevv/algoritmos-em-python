"""Equação diofantina linear.

Resolve ``a*x + b*y = c`` nos inteiros. Pela identidade de Bézout, existe
solução se, e somente se, ``mdc(a, b)`` divide ``c``. O algoritmo de Euclides
estendido fornece ``x`` e ``y`` com ``a*x + b*y = mdc(a, b)``; multiplicar os
dois por ``c / mdc(a, b)`` dá uma solução particular. As demais são obtidas
somando a ela múltiplos inteiros de ``(b / mdc, -a / mdc)``.

Complexidade: O(log min(|a|, |b|)) de tempo e O(1) de memória para a solução
geral. Listar as soluções não negativas custa ainda O(k) de tempo e memória,
em que k é a quantidade de soluções.
"""


def _euclides_estendido(a: int, b: int) -> tuple[int, int, int]:
    """Retorna ``(g, x, y)`` com ``a*x + b*y == g`` e ``g == mdc(a, b) >= 0``.

    >>> _euclides_estendido(30, 12)
    (6, 1, -2)
    >>> _euclides_estendido(-5, 0)
    (5, -1, 0)
    """
    resto_anterior, resto = a, b
    x_anterior, x = 1, 0
    y_anterior, y = 0, 1
    while resto != 0:
        quociente = resto_anterior // resto
        resto_anterior, resto = resto, resto_anterior - quociente * resto
        x_anterior, x = x, x_anterior - quociente * x
        y_anterior, y = y, y_anterior - quociente * y
    if resto_anterior < 0:
        return -resto_anterior, -x_anterior, -y_anterior
    return resto_anterior, x_anterior, y_anterior


def resolver_equacao_diofantina(
    a: int, b: int, c: int
) -> tuple[tuple[int, int], tuple[int, int]] | None:
    """Resolve ``a*x + b*y = c`` e retorna ``((x, y), (passo_x, passo_y))``.

    Todas as soluções têm a forma ``(x + t*passo_x, y + t*passo_y)``, com ``t``
    inteiro. Quando ``b`` não é zero, o ``x`` retornado é o menor não negativo.
    Retorna ``None`` se não houver solução inteira e lança ``ValueError`` se
    ``a`` e ``b`` forem ambos zero.

    >>> resolver_equacao_diofantina(3, 5, 1)
    ((2, -1), (5, -3))
    >>> resolver_equacao_diofantina(6, 9, 21)
    ((2, 1), (3, -2))
    >>> resolver_equacao_diofantina(6, 9, 20) is None
    True
    """
    if a == 0 and b == 0:
        raise ValueError("a e b não podem ser ambos zero")
    mdc, x, _ = _euclides_estendido(a, b)
    if c % mdc != 0:
        return None
    passo_x, passo_y = b // mdc, -a // mdc
    if b == 0:
        return (c // a, 0), (passo_x, passo_y)
    x = x * (c // mdc) % abs(passo_x)
    y = (c - a * x) // b
    return (x, y), (passo_x, passo_y)


def solucoes_nao_negativas(a: int, b: int, c: int) -> list[tuple[int, int]]:
    """Lista, com ``x`` crescente, as soluções de ``a*x + b*y = c`` com x, y >= 0.

    Exige ``a`` e ``b`` positivos, o que garante uma quantidade finita de
    soluções. Serve, por exemplo, para saber de quantas formas se paga um valor
    ``c`` usando apenas notas de ``a`` e de ``b``.

    >>> solucoes_nao_negativas(2, 5, 20)
    [(0, 4), (5, 2), (10, 0)]
    >>> solucoes_nao_negativas(3, 5, 7)
    []
    """
    if a <= 0 or b <= 0:
        raise ValueError("a e b devem ser positivos")
    solucao = resolver_equacao_diofantina(a, b, c)
    if solucao is None:
        return []
    (x, y), (passo_x, passo_y) = solucao
    solucoes = []
    while y >= 0:
        solucoes.append((x, y))
        x += passo_x
        y += passo_y
    return solucoes
