"""Função de Möbius.

A função de Möbius μ(n) resume a fatoração de um inteiro positivo:

- μ(n) = 0 se algum primo ao quadrado divide n;
- μ(n) = 1 se n é produto de uma quantidade par de primos distintos;
- μ(n) = -1 se n é produto de uma quantidade ímpar de primos distintos.

Como 1 é o produto de zero primos, μ(1) = 1. Para um único número, basta
fatorar por divisão e parar no primeiro fator repetido. Para todos os números
até um limite, o crivo linear visita cada composto uma única vez, pelo seu
menor fator primo p: μ(p * m) = -μ(m) se p não divide m, e 0 se divide.

Complexidade: O(raiz de n) de tempo e O(1) de memória para um número;
O(n) de tempo e de memória para todos os números até n.
"""


def funcao_de_mobius(n: int) -> int:
    """Retorna μ(n), que vale -1, 0 ou 1.

    Lança ValueError se ``n`` for menor que 1.

    >>> funcao_de_mobius(30)
    -1
    >>> funcao_de_mobius(6)
    1
    >>> funcao_de_mobius(12)
    0
    """
    if n < 1:
        raise ValueError("n deve ser um inteiro positivo")
    resultado = 1
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            n //= divisor
            if n % divisor == 0:
                return 0
            resultado = -resultado
        divisor += 1
    if n > 1:
        resultado = -resultado
    return resultado


def mobius_ate(limite: int) -> list[int]:
    """Retorna a lista com μ(1), μ(2), ..., μ(limite), usando o crivo linear.

    Lança ValueError se ``limite`` for negativo.

    >>> mobius_ate(10)
    [1, -1, -1, 0, -1, 1, -1, 0, 0, 1]
    >>> mobius_ate(0)
    []
    """
    if limite < 0:
        raise ValueError("limite não pode ser negativo")
    if limite == 0:
        return []
    valores = [0] * (limite + 1)
    valores[1] = 1
    composto = [False] * (limite + 1)
    primos: list[int] = []
    for numero in range(2, limite + 1):
        if not composto[numero]:
            primos.append(numero)
            valores[numero] = -1
        for primo in primos:
            produto = primo * numero
            if produto > limite:
                break
            composto[produto] = True
            if numero % primo == 0:
                # primo ao quadrado divide o produto: o valor continua 0.
                break
            valores[produto] = -valores[numero]
    return valores[1:]
