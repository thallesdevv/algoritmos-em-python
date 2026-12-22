"""Fibonacci com memoização.

Na sequência de Fibonacci cada termo é a soma dos dois anteriores, com
F(0) = 0 e F(1) = 1: 0, 1, 1, 2, 3, 5, 8, 13...

A recursão ingênua F(n) = F(n - 1) + F(n - 2) recalcula os mesmos termos
muitas vezes e leva tempo exponencial. A memoização guarda cada termo num
dicionário na primeira vez em que ele é calculado, e as chamadas seguintes só
consultam o valor pronto.

A recursão ainda empilha uma chamada para cada termo novo: em Python, valores
perto do limite de recursão (1000 por padrão) causam ``RecursionError``. Para
índices grandes, prefira a versão iterativa.

Complexidade: as duas versões fazem O(n) somas. A memoizada usa O(n) de
memória, pelo dicionário e pela pilha de chamadas, e a iterativa usa O(1) (sem
contar o tamanho dos próprios números, que crescem com n).
"""


def fibonacci_memoizado(n: int, memo: dict[int, int] | None = None) -> int:
    """Retorna o termo de índice ``n`` por recursão com memoização.

    ``memo`` guarda os termos já calculados. Passe o mesmo dicionário em várias
    chamadas para reaproveitá-los; sem ele, cada chamada começa do zero.

    Levanta ``ValueError`` se ``n`` for negativo.

    >>> fibonacci_memoizado(10)
    55
    >>> fibonacci_memoizado(0)
    0
    >>> termos = {}
    >>> fibonacci_memoizado(4, termos)
    3
    >>> termos
    {2: 1, 3: 2, 4: 3}
    """
    if n < 0:
        raise ValueError("n deve ser maior ou igual a zero")
    if n <= 1:
        return n
    if memo is None:
        memo = {}
    if n not in memo:
        memo[n] = fibonacci_memoizado(n - 1, memo) + fibonacci_memoizado(n - 2, memo)
    return memo[n]


def fibonacci_iterativo(n: int) -> int:
    """Retorna o termo de índice ``n`` guardando só os dois últimos termos.

    Levanta ``ValueError`` se ``n`` for negativo.

    >>> fibonacci_iterativo(10)
    55
    >>> fibonacci_iterativo(1)
    1
    """
    if n < 0:
        raise ValueError("n deve ser maior ou igual a zero")
    atual, proximo = 0, 1
    for _ in range(n):
        atual, proximo = proximo, atual + proximo
    return atual
