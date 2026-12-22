"""Coeficiente binomial.

C(n, k) conta de quantas formas é possível escolher k elementos de um conjunto
com n, sem considerar a ordem. É também o k-ésimo valor da linha n do triângulo
de Pascal (contando a partir de zero).

A definição n! / (k! * (n - k)!) exige fatoriais enormes. Este módulo traz duas
alternativas:

- Fórmula multiplicativa: usa C(n, i) = C(n, i - 1) * (n - i + 1) / i. Cada
  divisão é exata, então basta aritmética inteira. Como C(n, k) = C(n, n - k),
  calcula-se sempre com o menor dos dois.
- Triângulo de Pascal: usa C(n, k) = C(n - 1, k - 1) + C(n - 1, k), só com
  somas, e produz a linha n inteira.

Complexidade, em número de operações aritméticas:

- coeficiente_binomial: O(min(k, n - k)) de tempo, O(1) de memória.
- linha_de_pascal: O(n²) de tempo, O(n) de memória.
"""


def coeficiente_binomial(n: int, k: int) -> int:
    """Retorna C(n, k), o número de combinações de ``n`` elementos ``k`` a ``k``.

    Quando ``k`` é maior que ``n`` não há escolha possível e o resultado é 0.
    Levanta ``ValueError`` se ``n`` ou ``k`` for negativo.

    >>> coeficiente_binomial(5, 2)
    10
    >>> coeficiente_binomial(60, 6)
    50063860
    >>> coeficiente_binomial(3, 5)
    0
    """
    if n < 0 or k < 0:
        raise ValueError("n e k devem ser não negativos")
    if k > n:
        return 0
    k = min(k, n - k)
    resultado = 1
    for i in range(1, k + 1):
        # Multiplicar antes de dividir garante que a divisão seja exata.
        resultado = resultado * (n - i + 1) // i
    return resultado


def linha_de_pascal(n: int) -> list[int]:
    """Retorna a linha ``n`` do triângulo de Pascal: [C(n, 0), ..., C(n, n)].

    Levanta ``ValueError`` se ``n`` for negativo.

    >>> linha_de_pascal(0)
    [1]
    >>> linha_de_pascal(4)
    [1, 4, 6, 4, 1]
    """
    if n < 0:
        raise ValueError("n deve ser não negativo")
    linha = [1]
    for _ in range(n):
        # Da direita para a esquerda, linha[j - 1] ainda é da linha anterior.
        linha.append(1)
        for j in range(len(linha) - 2, 0, -1):
            linha[j] += linha[j - 1]
    return linha
