"""Radix sort.

Ordena números inteiros dígito a dígito, sem comparar um item com outro. Esta
é a versão LSD (*least significant digit*): começa pelo dígito menos
significativo e termina no mais significativo.

Em cada passada, os itens são redistribuídos de forma estável pelo dígito da
vez, usando um counting sort com ``base`` posições. Como cada passada é
estável, a ordem obtida pelos dígitos anteriores é preservada entre itens que
têm o mesmo dígito atual; depois da passada do dígito mais significativo, a
lista está ordenada.

Números negativos são tratados separadamente: o algoritmo ordena os valores
absolutos dos negativos, inverte o resultado e o coloca antes dos não
negativos.

Sendo ``n`` a quantidade de itens, ``b`` a base e ``d`` a quantidade de
dígitos do maior valor absoluto na base ``b``:

Complexidade:
- tempo: O(d * (n + b)) no melhor, no médio e no pior caso;
- memória: O(n + b), para a lista auxiliar e o vetor de contagens.
"""

from collections.abc import Iterable


def ordenar_por_digito(itens: list[int], expoente: int, base: int = 10) -> list[int]:
    """Retorna uma nova lista com ``itens`` (não negativos) ordenados de forma
    estável pelo dígito de peso ``expoente`` na ``base`` dada.

    >>> ordenar_por_digito([170, 45, 75, 90], 1)
    [170, 90, 45, 75]
    >>> ordenar_por_digito([5, 2, 7, 4], 1, base=2)
    [2, 4, 5, 7]
    """
    contagens = [0] * base
    for valor in itens:
        contagens[(valor // expoente) % base] += 1

    # Soma acumulada: contagens[d] passa a ser a posição logo após o último
    # item com dígito d na saída.
    for digito in range(1, base):
        contagens[digito] += contagens[digito - 1]

    resultado = [0] * len(itens)
    for valor in reversed(itens):
        digito = (valor // expoente) % base
        contagens[digito] -= 1
        resultado[contagens[digito]] = valor
    return resultado


def _radix_nao_negativos(itens: list[int], base: int) -> list[int]:
    """Ordena inteiros não negativos com passadas de ``ordenar_por_digito``."""
    if not itens:
        return []
    maior = itens[0]
    for valor in itens:
        if valor > maior:
            maior = valor

    resultado = list(itens)
    expoente = 1
    while maior // expoente > 0:
        resultado = ordenar_por_digito(resultado, expoente, base)
        expoente *= base
    return resultado


def radix_sort(
    itens: Iterable[int], base: int = 10, decrescente: bool = False
) -> list[int]:
    """Retorna uma nova lista com os inteiros de ``itens`` ordenados.

    A entrada não é modificada. ``base`` define quantos valores cada dígito
    pode ter (pelo menos 2). Com ``decrescente=True``, ordena do maior para o
    menor.

    >>> radix_sort([170, 45, 75, 90, 802, 24, 2, 66])
    [2, 24, 45, 66, 75, 90, 170, 802]
    >>> radix_sort([3, -10, 0, -1, 25], base=2)
    [-10, -1, 0, 3, 25]
    >>> radix_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> radix_sort([])
    []
    >>> radix_sort([1, 2.5])
    Traceback (most recent call last):
        ...
    ValueError: radix sort so ordena inteiros: 2.5 nao e int
    >>> radix_sort([1, 2], base=1)
    Traceback (most recent call last):
        ...
    ValueError: base deve ser um inteiro maior ou igual a 2, nao 1
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")
    if not isinstance(base, int) or isinstance(base, bool) or base < 2:
        raise ValueError(f"base deve ser um inteiro maior ou igual a 2, nao {base!r}")

    valores = list(itens)
    for valor in valores:
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise ValueError(f"radix sort so ordena inteiros: {valor!r} nao e int")

    negativos = [-valor for valor in valores if valor < 0]
    nao_negativos = [valor for valor in valores if valor >= 0]

    # Os negativos são ordenados pelo valor absoluto; o maior valor absoluto
    # é o menor número, por isso a lista é percorrida de trás para frente.
    negativos_ordenados = [
        -valor for valor in reversed(_radix_nao_negativos(negativos, base))
    ]
    resultado = negativos_ordenados + _radix_nao_negativos(nao_negativos, base)

    if decrescente:
        resultado.reverse()
    return resultado
