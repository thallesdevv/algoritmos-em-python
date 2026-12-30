"""Embaralhamento de Fisher-Yates.

Percorre a lista do fim para o começo e troca cada posição ``i`` com uma
posição sorteada entre 0 e ``i``, inclusive. Como o elemento da posição ``i`` é
escolhido entre ``i + 1`` candidatos com a mesma chance, as n! permutações são
igualmente prováveis (supondo um gerador de números aleatórios uniforme).

Sortear sempre entre todas as n posições parece equivalente, mas é um erro
clássico: são n^n sequências de sorteios para n! permutações e, para n > 2, a
divisão não é exata, então algumas permutações saem mais do que outras.

Parar depois de k trocas fornece uma amostra de k elementos sem reposição.

O módulo ``random`` não serve para fins criptográficos; nesse caso, passe um
gerador ``random.SystemRandom()``.

Complexidade: O(n) de tempo e O(1) de memória extra para embaralhar no lugar;
``embaralhado`` e ``amostra`` usam O(n) de memória por copiarem a entrada.
"""

import random
from collections.abc import Iterable
from typing import Any


def embaralhar(itens: list[Any], gerador: random.Random | None = None) -> None:
    """Embaralha ``itens`` no lugar, usando ``gerador`` se ele for informado.

    >>> cartas = [1, 2, 3, 4, 5]
    >>> embaralhar(cartas)
    >>> set(cartas) == {1, 2, 3, 4, 5}
    True
    >>> unico = ["a"]
    >>> embaralhar(unico)
    >>> unico
    ['a']
    """
    sorteio = gerador if gerador is not None else random.Random()
    for i in range(len(itens) - 1, 0, -1):
        j = sorteio.randrange(i + 1)
        itens[i], itens[j] = itens[j], itens[i]


def embaralhado(itens: Iterable[Any], gerador: random.Random | None = None) -> list[Any]:
    """Retorna uma nova lista embaralhada, sem alterar ``itens``.

    >>> embaralhado([])
    []
    >>> original = (1, 2, 3)
    >>> len(embaralhado(original))
    3
    >>> original
    (1, 2, 3)
    """
    copia = list(itens)
    embaralhar(copia, gerador)
    return copia


def amostra(
    itens: Iterable[Any], quantidade: int, gerador: random.Random | None = None
) -> list[Any]:
    """Sorteia ``quantidade`` elementos de ``itens``, sem reposição.

    Lança ValueError se ``quantidade`` for negativa ou maior que o total.

    >>> len(amostra(range(100), 3))
    3
    >>> amostra([7], 1)
    [7]
    >>> amostra([1, 2], 3)
    Traceback (most recent call last):
        ...
    ValueError: a quantidade deve estar entre 0 e 2
    """
    copia = list(itens)
    total = len(copia)
    if not 0 <= quantidade <= total:
        raise ValueError(f"a quantidade deve estar entre 0 e {total}")
    sorteio = gerador if gerador is not None else random.Random()
    for i in range(quantidade):
        j = sorteio.randrange(i, total)
        copia[i], copia[j] = copia[j], copia[i]
    return copia[:quantidade]
