"""Teste de primalidade.

Decide se um número inteiro é primo por divisão por tentativa. Se n é composto,
ele tem um divisor menor ou igual à raiz quadrada de n, então basta testar até
lá. Além disso, todo primo maior que 3 tem a forma 6k - 1 ou 6k + 1, pois os
demais inteiros são múltiplos de 2 ou de 3; por isso só esses candidatos são
testados.

Complexidade: O(√n) de tempo, O(1) de memória.
"""


def eh_primo(numero: int) -> bool:
    """Retorna True se ``numero`` for primo, ou False caso contrário.

    Números menores que 2, incluindo os negativos, não são primos.
    Lança ValueError se ``numero`` não for inteiro.

    >>> eh_primo(29)
    True
    >>> eh_primo(91)
    False
    >>> eh_primo(1)
    False
    """
    if not isinstance(numero, int) or isinstance(numero, bool):
        raise ValueError("o número deve ser inteiro")
    if numero < 2:
        return False
    if numero < 4:
        return True
    if numero % 2 == 0 or numero % 3 == 0:
        return False
    divisor = 5
    while divisor * divisor <= numero:
        if numero % divisor == 0 or numero % (divisor + 2) == 0:
            return False
        divisor += 6
    return True
