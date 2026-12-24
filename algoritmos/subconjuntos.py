"""Subconjuntos.

Gera todos os subconjuntos de uma coleção (o conjunto das partes). Usa
backtracking: cada subconjunto é estendido apenas com elementos que vêm depois
do último escolhido, o que evita gerar a mesma escolha em outra ordem.

Inclui também a versão com máscara de bits, em que cada número de 0 a 2^n - 1
representa um subconjunto, uma versão que não repete resultados quando há
elementos iguais e outra que gera só os subconjuntos de um dado tamanho.

Complexidade: O(n * 2^n) de tempo para gerar os 2^n subconjuntos de n elementos,
O(n) de memória além dos resultados. A versão sem repetições gasta mais O(n^2)
de tempo para agrupar os elementos iguais. Gerar os subconjuntos de tamanho k
leva no máximo O(k * n * C(n, k)) de tempo.
"""

from collections.abc import Iterator, Sequence
from typing import Any


def gerar_subconjuntos(itens: Sequence[Any]) -> Iterator[list[Any]]:
    """Gera os subconjuntos de ``itens``, tratando elementos iguais como distintos.

    >>> list(gerar_subconjuntos([1, 2, 3]))
    [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    >>> list(gerar_subconjuntos([]))
    [[]]
    """
    atual: list[Any] = []

    def estender(inicio: int) -> Iterator[list[Any]]:
        yield atual.copy()
        for i in range(inicio, len(itens)):
            atual.append(itens[i])
            yield from estender(i + 1)
            atual.pop()

    yield from estender(0)


def gerar_subconjuntos_bits(itens: Sequence[Any]) -> Iterator[list[Any]]:
    """Gera os subconjuntos de ``itens`` usando máscaras de bits.

    O elemento da posição ``i`` entra no subconjunto se o bit ``i`` da máscara
    estiver ligado.

    >>> list(gerar_subconjuntos_bits([1, 2, 3]))
    [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    >>> list(gerar_subconjuntos_bits("a"))
    [[], ['a']]
    """
    n = len(itens)
    for mascara in range(1 << n):
        yield [itens[i] for i in range(n) if mascara & (1 << i)]


def gerar_subconjuntos_unicos(itens: Sequence[Any]) -> Iterator[list[Any]]:
    """Gera os subconjuntos de ``itens`` sem repetir resultados iguais.

    A ordem dos elementos não diferencia subconjuntos: ``[1, 2]`` e ``[2, 1]``
    contam como o mesmo. Elementos iguais saem sempre juntos.

    >>> list(gerar_subconjuntos_unicos([1, 2, 2]))
    [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    >>> list(gerar_subconjuntos_unicos([1, 2, 1]))
    [[], [1], [1, 1], [1, 1, 2], [1, 2], [2]]
    """
    # Agrupa por igualdade, para aceitar itens não hasheáveis ou sem ordem.
    grupos: list[list[Any]] = []
    for item in itens:
        for grupo in grupos:
            if grupo[0] == item:
                grupo.append(item)
                break
        else:
            grupos.append([item])
    agrupados = [item for grupo in grupos for item in grupo]
    atual: list[Any] = []

    def estender(inicio: int) -> Iterator[list[Any]]:
        yield atual.copy()
        for i in range(inicio, len(agrupados)):
            # Um valor igual ao anterior neste nível repetiria o mesmo ramo.
            if i > inicio and agrupados[i] == agrupados[i - 1]:
                continue
            atual.append(agrupados[i])
            yield from estender(i + 1)
            atual.pop()

    yield from estender(0)


def gerar_subconjuntos_de_tamanho(
    itens: Sequence[Any], tamanho: int
) -> Iterator[list[Any]]:
    """Gera os subconjuntos de ``itens`` com exatamente ``tamanho`` elementos.

    Lança ValueError, ao iniciar a iteração, se ``tamanho`` for negativo.

    >>> list(gerar_subconjuntos_de_tamanho([1, 2, 3], 2))
    [[1, 2], [1, 3], [2, 3]]
    >>> list(gerar_subconjuntos_de_tamanho([1, 2], 3))
    []
    """
    if tamanho < 0:
        raise ValueError("tamanho não pode ser negativo")
    atual: list[Any] = []

    def estender(inicio: int) -> Iterator[list[Any]]:
        faltam = tamanho - len(atual)
        if faltam == 0:
            yield atual.copy()
            return
        # Para antes que os elementos restantes sejam poucos para completar.
        for i in range(inicio, len(itens) - faltam + 1):
            atual.append(itens[i])
            yield from estender(i + 1)
            atual.pop()

    yield from estender(0)
