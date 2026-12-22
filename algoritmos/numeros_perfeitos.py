"""Números perfeitos.

Um número é perfeito quando é igual à soma dos seus divisores próprios (todos
os divisores positivos, menos ele mesmo). Por exemplo: 6 = 1 + 2 + 3.

Para testar um número, os divisores são encontrados em pares: se ``d`` divide
``n``, então ``n // d`` também divide, e basta procurar até a raiz de ``n``.

Para listar os perfeitos, usa-se o teorema de Euclides-Euler: todo perfeito par
tem a forma 2^(p-1) * (2^p - 1), em que 2^p - 1 é primo. Não se conhece nenhum
perfeito ímpar, e já se provou que, se existir, ele é maior que 10^1500.

Complexidade: O(√n) de tempo e O(1) de memória para testar um número. A
listagem até ``limite`` testa O(log limite) candidatos 2^p - 1, cada um da
ordem de √limite, o que dá O(limite^(1/4)) de tempo no total.
"""


def soma_divisores_proprios(n: int) -> int:
    """Retorna a soma dos divisores positivos de ``n`` menores que ``n``.

    >>> soma_divisores_proprios(12)
    16
    >>> soma_divisores_proprios(1)
    0
    """
    if n < 1:
        raise ValueError("n deve ser um inteiro positivo")
    if n == 1:
        return 0
    soma = 1
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            soma += divisor
            par = n // divisor
            if par != divisor:
                soma += par
        divisor += 1
    return soma


def eh_perfeito(n: int) -> bool:
    """Diz se ``n`` é igual à soma dos seus divisores próprios.

    >>> eh_perfeito(28)
    True
    >>> eh_perfeito(12)
    False
    """
    return soma_divisores_proprios(n) == n


def numeros_perfeitos(limite: int) -> list[int]:
    """Lista, em ordem crescente, os números perfeitos até ``limite`` (inclusive).

    >>> numeros_perfeitos(500)
    [6, 28, 496]
    >>> numeros_perfeitos(5)
    []
    """
    if limite < 0:
        raise ValueError("limite não pode ser negativo")
    perfeitos = []
    expoente = 2
    while True:
        mersenne = 2**expoente - 1
        candidato = 2 ** (expoente - 1) * mersenne
        if candidato > limite:
            return perfeitos
        # Um número maior que 1 é primo quando seu único divisor próprio é 1.
        if soma_divisores_proprios(mersenne) == 1:
            perfeitos.append(candidato)
        expoente += 1
