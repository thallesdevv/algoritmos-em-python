"""Teorema chinês do resto.

Resolve um sistema de congruências: encontra o inteiro x que deixa resto r1
na divisão por m1, resto r2 na divisão por m2, e assim por diante. Quando os
módulos são coprimos dois a dois, o teorema garante que existe exatamente uma
solução entre 0 e o produto dos módulos.

A implementação junta as congruências uma de cada vez. Se x = r1 (mod m1) já
está resolvida, todas as soluções têm a forma r1 + m1 * k. Basta achar o k que
também satisfaz a próxima congruência:

    m1 * k = r2 - r1 (mod m2)

O algoritmo de Euclides estendido fornece esse k. O par é então substituído
por uma única congruência, cujo módulo é o MMC de m1 e m2.

Esse método também aceita módulos que não são coprimos. Nesse caso, só há
solução se mdc(m1, m2) dividir r2 - r1; caso contrário, as congruências se
contradizem, como em "x é par" e "x deixa resto 1 na divisão por 4".

Complexidade: O(n log M) operações aritméticas de tempo, sendo n o número de
congruências e M o maior módulo, e O(1) de memória adicional.
"""

from collections.abc import Sequence


def _mdc_e_coeficiente(a: int, b: int) -> tuple[int, int]:
    """Retorna ``(d, p)`` com ``d = mdc(a, b)`` e ``a * p = d (mod b)``.

    >>> _mdc_e_coeficiente(3, 5)
    (1, 2)
    >>> _mdc_e_coeficiente(4, 6)
    (2, -1)
    """
    p_anterior, p = 1, 0
    while b != 0:
        quociente = a // b
        a, b = b, a - quociente * b
        p_anterior, p = p, p_anterior - quociente * p
    return a, p_anterior


def _validar_inteiros(valores: Sequence[int], nome: str) -> None:
    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ValueError(f"{nome} devem ser inteiros")


def teorema_chines_do_resto(
    restos: Sequence[int], modulos: Sequence[int]
) -> tuple[int, int]:
    """Resolve ``x = restos[i] (mod modulos[i])`` para todo ``i``.

    Retorna ``(x, m)``: ``x`` é a menor solução não negativa e ``m`` é o MMC
    dos módulos. As demais soluções são ``x + m``, ``x + 2 * m`` etc.

    Lança ``ValueError`` se as entradas forem inválidas ou se o sistema não
    tiver solução.

    >>> teorema_chines_do_resto([2, 3, 2], [3, 5, 7])
    (23, 105)
    >>> teorema_chines_do_resto([1, 3], [4, 6])
    (9, 12)
    >>> teorema_chines_do_resto([0, 1], [2, 4])
    Traceback (most recent call last):
        ...
    ValueError: o sistema de congruências não tem solução
    """
    if len(restos) != len(modulos):
        raise ValueError("restos e módulos devem ter a mesma quantidade")
    if len(restos) == 0:
        raise ValueError("informe pelo menos uma congruência")
    _validar_inteiros(restos, "os restos")
    _validar_inteiros(modulos, "os módulos")
    if any(modulo <= 0 for modulo in modulos):
        raise ValueError("os módulos devem ser positivos")

    solucao, modulo_total = 0, 1
    for resto, modulo in zip(restos, modulos):
        divisor, coeficiente = _mdc_e_coeficiente(modulo_total, modulo)
        diferenca = resto - solucao
        if diferenca % divisor != 0:
            raise ValueError("o sistema de congruências não tem solução")
        modulo_reduzido = modulo // divisor
        k = diferenca // divisor * coeficiente % modulo_reduzido
        solucao += modulo_total * k
        modulo_total *= modulo_reduzido
    return solucao, modulo_total
