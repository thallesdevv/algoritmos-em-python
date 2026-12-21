"""MMC (mínimo múltiplo comum).

O MMC de dois inteiros é o menor inteiro positivo que é múltiplo de ambos.
Como mdc(a, b) * mmc(a, b) = |a * b|, basta calcular o MDC pelo algoritmo de
Euclides e obter mmc(a, b) = |a| / mdc(a, b) * |b|. A divisão vem antes da
multiplicação para manter os valores intermediários pequenos. Por convenção,
o MMC é 0 quando algum dos números é 0.

Para mais de dois números, o MMC é associativo: acumula-se o resultado,
combinando-o com um número de cada vez.

Complexidade: O(log min(|a|, |b|)) de tempo para dois números, O(1) de
memória. Para uma sequência, faz-se um cálculo desses por elemento.
"""

from collections.abc import Iterable

from algoritmos.mdc_euclides import mdc


def mmc(a: int, b: int) -> int:
    """Retorna o mínimo múltiplo comum de ``a`` e ``b`` (sempre >= 0).

    Levanta ``ValueError`` se algum dos valores não for inteiro.

    >>> mmc(4, 6)
    12
    >>> mmc(-3, 5)
    15
    >>> mmc(0, 7)
    0
    """
    divisor = mdc(a, b)
    if divisor == 0:
        return 0
    return abs(a) // divisor * abs(b)


def mmc_de_varios(numeros: Iterable[int]) -> int:
    """Retorna o mínimo múltiplo comum de todos os ``numeros``.

    Levanta ``ValueError`` se não houver nenhum número ou se algum deles não
    for inteiro.

    >>> mmc_de_varios([2, 3, 4])
    12
    >>> mmc_de_varios([7])
    7
    """
    resultado = 1
    vazio = True
    for numero in numeros:
        resultado = mmc(resultado, numero)
        vazio = False
    if vazio:
        raise ValueError("numeros deve ter pelo menos um elemento")
    return resultado
