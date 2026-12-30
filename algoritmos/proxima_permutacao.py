"""Próxima permutação lexicográfica.

Dada uma sequência, encontra a permutação que vem logo depois dela na ordem do
dicionário, sem gerar as demais:

1. Procura, da direita para a esquerda, o primeiro item menor que o seu vizinho
   da direita (o pivô). Tudo depois dele está em ordem não crescente, ou seja,
   já é o maior arranjo possível daquele sufixo.
2. Troca o pivô pelo item mais à direita que seja maior que ele.
3. Inverte o sufixo, que passa a ser o menor arranjo possível.

Se não houver pivô, a sequência já é a última permutação. Itens repetidos são
tratados naturalmente: permutações iguais não aparecem duas vezes.

Complexidade: O(n) de tempo no pior caso e O(n) de memória para a cópia
devolvida. Ao percorrer todas as permutações de itens distintos, o número médio
de trocas por passo é constante.
"""

from collections.abc import Iterator, Sequence
from typing import Any


def _inverter_a_partir_de(itens: list[Any], inicio: int) -> None:
    """Inverte, no próprio lugar, o trecho de ``inicio`` até o fim da lista.

    >>> valores = [1, 2, 3, 4]
    >>> _inverter_a_partir_de(valores, 1)
    >>> valores
    [1, 4, 3, 2]
    >>> _inverter_a_partir_de(valores, 4)
    >>> valores
    [1, 4, 3, 2]
    """
    fim = len(itens) - 1
    while inicio < fim:
        itens[inicio], itens[fim] = itens[fim], itens[inicio]
        inicio += 1
        fim -= 1


def proxima_permutacao(itens: Sequence[Any]) -> list[Any] | None:
    """Retorna a permutação seguinte a ``itens``, ou None se for a última.

    A sequência recebida não é modificada.

    >>> proxima_permutacao([1, 2, 3])
    [1, 3, 2]
    >>> proxima_permutacao([1, 3, 5, 4, 2])
    [1, 4, 2, 3, 5]
    >>> proxima_permutacao([3, 2, 1]) is None
    True
    """
    resultado = list(itens)
    pivo = len(resultado) - 2
    while pivo >= 0 and not resultado[pivo] < resultado[pivo + 1]:
        pivo -= 1
    if pivo < 0:
        return None
    sucessor = len(resultado) - 1
    while not resultado[pivo] < resultado[sucessor]:
        sucessor -= 1
    resultado[pivo], resultado[sucessor] = resultado[sucessor], resultado[pivo]
    _inverter_a_partir_de(resultado, pivo + 1)
    return resultado


def permutacao_anterior(itens: Sequence[Any]) -> list[Any] | None:
    """Retorna a permutação anterior a ``itens``, ou None se for a primeira.

    É o mesmo algoritmo com as comparações invertidas.

    >>> permutacao_anterior([1, 3, 2])
    [1, 2, 3]
    >>> permutacao_anterior([1, 2, 3]) is None
    True
    """
    resultado = list(itens)
    pivo = len(resultado) - 2
    while pivo >= 0 and not resultado[pivo + 1] < resultado[pivo]:
        pivo -= 1
    if pivo < 0:
        return None
    antecessor = len(resultado) - 1
    while not resultado[antecessor] < resultado[pivo]:
        antecessor -= 1
    resultado[pivo], resultado[antecessor] = resultado[antecessor], resultado[pivo]
    _inverter_a_partir_de(resultado, pivo + 1)
    return resultado


def permutacoes_seguintes(itens: Sequence[Any]) -> Iterator[list[Any]]:
    """Gera ``itens`` e todas as permutações posteriores, em ordem crescente.

    Para obter todas as permutações, comece pela sequência em ordem crescente.

    >>> list(permutacoes_seguintes([1, 1, 2]))
    [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    >>> ["".join(p) for p in permutacoes_seguintes("bca")]
    ['bca', 'cab', 'cba']
    """
    atual: list[Any] | None = list(itens)
    while atual is not None:
        # Entrega uma cópia, para que alterá-la não afete a geração.
        yield list(atual)
        atual = proxima_permutacao(atual)
