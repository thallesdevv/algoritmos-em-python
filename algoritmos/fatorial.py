"""Fatorial (iterativo e recursivo).

O fatorial de n, escrito n!, é o produto de todos os inteiros de 1 até n, com
0! = 1 por definição. Ele conta de quantas formas é possível ordenar n itens.

A versão iterativa acumula o produto num laço. A recursiva segue direto a
definição n! = n * (n - 1)!, mas empilha uma chamada para cada valor de n: em
Python, valores perto do limite de recursão (1000 por padrão) causam
``RecursionError``. Para números grandes, prefira a versão iterativa.

Complexidade: as duas fazem O(n) multiplicações. A iterativa usa O(1) de
memória auxiliar e a recursiva usa O(n), por causa da pilha de chamadas (sem
contar o tamanho do próprio resultado, que cresce com n).
"""


def fatorial_iterativo(n: int) -> int:
    """Retorna ``n!`` multiplicando os inteiros de 2 até ``n`` num laço.

    Levanta ``ValueError`` se ``n`` for negativo.

    >>> fatorial_iterativo(5)
    120
    >>> fatorial_iterativo(0)
    1
    """
    if n < 0:
        raise ValueError("n deve ser maior ou igual a zero")
    resultado = 1
    for fator in range(2, n + 1):
        resultado *= fator
    return resultado


def fatorial_recursivo(n: int) -> int:
    """Retorna ``n!`` aplicando a definição ``n! = n * (n - 1)!``.

    Levanta ``ValueError`` se ``n`` for negativo.

    >>> fatorial_recursivo(5)
    120
    >>> fatorial_recursivo(1)
    1
    """
    if n < 0:
        raise ValueError("n deve ser maior ou igual a zero")
    if n <= 1:
        return 1
    return n * fatorial_recursivo(n - 1)
