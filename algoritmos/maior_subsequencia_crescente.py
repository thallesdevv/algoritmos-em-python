"""Maior subsequência crescente.

Encontra a maior subsequência estritamente crescente de uma sequência. Os
elementos escolhidos mantêm a ordem original, mas não precisam ser vizinhos.

Para cada comprimento possível, guarda o índice do menor elemento que encerra
uma subsequência crescente daquele tamanho. Esses finais ficam sempre em ordem
crescente, então uma busca binária acha onde cada novo item se encaixa: ou ele
estende a maior subsequência, ou melhora o final de uma menor. Guardar o
antecessor de cada item permite reconstruir a resposta no fim.

Complexidade: O(n log n) de tempo, O(n) de memória.
"""

from collections.abc import Sequence
from typing import Any


def maior_subsequencia_crescente(itens: Sequence[Any]) -> list[Any]:
    """Retorna uma maior subsequência estritamente crescente de ``itens``.

    Se houver mais de uma com o mesmo comprimento, retorna apenas uma delas.
    Lança ``ValueError`` se houver NaN, que não pode ser ordenado.

    >>> maior_subsequencia_crescente([10, 9, 2, 5, 3, 7, 101, 18])
    [2, 3, 7, 18]
    >>> maior_subsequencia_crescente([4, 4, 4])
    [4]
    >>> maior_subsequencia_crescente([])
    []
    """
    # NaN é o único valor numérico diferente de si mesmo.
    if any(item != item for item in itens):
        raise ValueError("a sequência não pode conter NaN")

    # finais[k] é o índice do menor final de uma subsequência de tamanho k + 1.
    finais: list[int] = []
    anteriores: list[int] = []

    for indice, item in enumerate(itens):
        posicao = _primeira_posicao(itens, finais, item)
        anteriores.append(finais[posicao - 1] if posicao > 0 else -1)
        if posicao == len(finais):
            finais.append(indice)
        else:
            finais[posicao] = indice

    resultado = []
    atual = finais[-1] if finais else -1
    while atual != -1:
        resultado.append(itens[atual])
        atual = anteriores[atual]
    resultado.reverse()
    return resultado


def comprimento_maior_subsequencia_crescente(itens: Sequence[Any]) -> int:
    """Retorna o comprimento da maior subsequência estritamente crescente.

    >>> comprimento_maior_subsequencia_crescente([10, 9, 2, 5, 3, 7, 101, 18])
    4
    >>> comprimento_maior_subsequencia_crescente([3, 2, 1])
    1
    """
    return len(maior_subsequencia_crescente(itens))


def _primeira_posicao(itens: Sequence[Any], finais: list[int], item: Any) -> int:
    """Retorna a primeira posição de ``finais`` cujo valor não é menor que ``item``.

    >>> _primeira_posicao([2, 5, 9], [0, 1, 2], 5)
    1
    >>> _primeira_posicao([2, 5, 9], [0, 1, 2], 10)
    3
    """
    inicio, fim = 0, len(finais)
    while inicio < fim:
        meio = (inicio + fim) // 2
        if itens[finais[meio]] < item:
            inicio = meio + 1
        else:
            fim = meio
    return inicio
