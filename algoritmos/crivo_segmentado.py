"""Crivo segmentado.

Encontra os números primos de um intervalo [inicio, fim] sem guardar na
memória todos os números até o fim. O crivo de Eratóstenes comum precisa de
uma tabela que começa no zero, o que é inviável para achar, por exemplo, os
primos entre 10^12 e 10^12 + 100.

Todo número composto até fim tem um fator primo menor ou igual a √fim. Então
basta achar esses primos-base com o crivo comum e usá-los para riscar os
múltiplos dentro do intervalo, que é percorrido em blocos. Cada bloco usa uma
tabela pequena, em que a posição i representa o número (início do bloco + i),
descartada antes de passar para o próximo.

Em cada bloco, o primeiro múltiplo de p a riscar é o menor que não fica antes
do bloco, mas nunca menor que p * p: os múltiplos anteriores a p * p têm um
fator primo menor, e o próprio p não pode ser riscado.

Complexidade: com blocos de tamanho B maior ou igual a √fim, que é o padrão,
O((m + √fim) log log fim) de tempo, em que m é o tamanho do intervalo, e
O(√fim + B) de memória, sem contar a lista de resultados.
"""

from collections.abc import Iterator
from math import isqrt

from algoritmos.crivo_de_eratostenes import crivo_de_eratostenes

_BLOCO_MINIMO = 32_768


def _validar_inteiro(valor: int, nome: str, minimo: int) -> None:
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError(f"{nome} deve ser um inteiro")
    if valor < minimo:
        raise ValueError(f"{nome} deve ser maior ou igual a {minimo}")


def _primos_do_bloco(inicio: int, fim: int, primos_base: list[int]) -> Iterator[int]:
    """Gera os primos de [inicio, fim], com ``inicio`` maior ou igual a 2."""
    eh_primo = bytearray([1]) * (fim - inicio + 1)
    for primo in primos_base:
        if primo * primo > fim:
            break
        # Arredonda inicio para cima, até o próximo múltiplo de primo.
        primeiro_multiplo = (inicio + primo - 1) // primo * primo
        primeiro_multiplo = max(primeiro_multiplo, primo * primo)
        for multiplo in range(primeiro_multiplo, fim + 1, primo):
            eh_primo[multiplo - inicio] = 0
    for posicao, marcado_como_primo in enumerate(eh_primo):
        if marcado_como_primo:
            yield inicio + posicao


def _percorrer_blocos(inicio: int, fim: int, tamanho_bloco: int) -> Iterator[int]:
    primos_base = crivo_de_eratostenes(isqrt(fim))
    for inicio_bloco in range(max(inicio, 2), fim + 1, tamanho_bloco):
        fim_bloco = min(inicio_bloco + tamanho_bloco - 1, fim)
        yield from _primos_do_bloco(inicio_bloco, fim_bloco, primos_base)


def gerar_primos(
    inicio: int, fim: int, tamanho_bloco: int | None = None
) -> Iterator[int]:
    """Gera, um a um e em ordem crescente, os primos de ``inicio`` a ``fim``.

    Os dois extremos fazem parte do intervalo. Só um bloco fica na memória por
    vez, por isso dá para percorrer intervalos longos. ``tamanho_bloco`` muda
    o consumo de memória e a velocidade, mas não o resultado.

    Levanta ``ValueError`` se os valores não forem inteiros, se ``inicio`` for
    negativo ou maior que ``fim``, ou se ``tamanho_bloco`` for menor que 1.

    >>> list(gerar_primos(10, 30))
    [11, 13, 17, 19, 23, 29]
    >>> next(gerar_primos(1_000_000, 2_000_000))
    1000003
    >>> sum(1 for _ in gerar_primos(0, 100_000))
    9592
    """
    _validar_inteiro(inicio, "inicio", 0)
    _validar_inteiro(fim, "fim", 0)
    if inicio > fim:
        raise ValueError("inicio não pode ser maior que fim")
    if tamanho_bloco is None:
        tamanho_bloco = max(isqrt(fim), _BLOCO_MINIMO)
    _validar_inteiro(tamanho_bloco, "tamanho_bloco", 1)
    return _percorrer_blocos(inicio, fim, tamanho_bloco)


def crivo_segmentado(
    inicio: int, fim: int, tamanho_bloco: int | None = None
) -> list[int]:
    """Retorna a lista dos primos de ``inicio`` a ``fim``, em ordem crescente.

    Aceita os mesmos argumentos de ``gerar_primos`` e faz as mesmas validações.

    >>> crivo_segmentado(100, 120)
    [101, 103, 107, 109, 113]
    >>> crivo_segmentado(10**12, 10**12 + 100)
    [1000000000039, 1000000000061, 1000000000063, 1000000000091]
    >>> crivo_segmentado(24, 28)
    []
    """
    return list(gerar_primos(inicio, fim, tamanho_bloco))
