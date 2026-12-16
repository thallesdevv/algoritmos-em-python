"""Busca por interpolação.

Encontra a posição de um valor numa sequência numérica ordenada estimando
onde ele deve estar, como quem procura um nome numa lista telefônica: em vez
de olhar sempre o meio (como a busca binária), calcula a posição provável por
interpolação linear entre o primeiro e o último valor do intervalo:

    posicao = inicio + (alvo - itens[inicio]) * (fim - inicio)
                       // (itens[fim] - itens[inicio])

Se o valor na posição estimada for menor que o alvo, a busca continua à
direita; se for maior, à esquerda.

Complexidade:
- tempo: O(log log n) em média quando os valores estão distribuídos de forma
  aproximadamente uniforme; O(n) no pior caso (distribuição muito desigual,
  como crescimento exponencial);
- memória: O(1).
"""

from collections.abc import Sequence
from numbers import Real


def busca_por_interpolacao(itens: Sequence[float], alvo: float) -> int:
    """Retorna o índice de ``alvo`` em ``itens`` (ordenada), ou -1 se não existir.

    Com valores repetidos, retorna o índice da primeira ocorrência.
    Os itens e o alvo precisam ser números reais (int ou float).

    >>> busca_por_interpolacao([10, 20, 30, 40, 50], 40)
    3
    >>> busca_por_interpolacao([10, 20, 30, 40, 50], 35)
    -1
    >>> busca_por_interpolacao([1, 2, 2, 2, 3], 2)
    1
    >>> busca_por_interpolacao([], 7)
    -1
    >>> busca_por_interpolacao(["a", "b"], "a")
    Traceback (most recent call last):
        ...
    ValueError: busca por interpolacao exige valores numericos
    """
    if not _eh_numero(alvo):
        raise ValueError("busca por interpolacao exige valores numericos")

    inicio, fim = 0, len(itens) - 1
    while inicio <= fim:
        menor, maior = itens[inicio], itens[fim]
        if not (_eh_numero(menor) and _eh_numero(maior)):
            raise ValueError("busca por interpolacao exige valores numericos")
        if alvo < menor or alvo > maior:
            return -1

        if menor == maior:
            # Todos os valores do intervalo são iguais (e iguais ao alvo, pois
            # menor <= alvo <= maior); não há como interpolar.
            posicao = inicio
        else:
            posicao = inicio + int((alvo - menor) * (fim - inicio) / (maior - menor))

        valor = itens[posicao]
        if not _eh_numero(valor):
            raise ValueError("busca por interpolacao exige valores numericos")
        if valor == alvo:
            while posicao > 0 and itens[posicao - 1] == alvo:
                posicao -= 1
            return posicao
        if valor < alvo:
            inicio = posicao + 1
        else:
            fim = posicao - 1
    return -1


def _eh_numero(valor: object) -> bool:
    """Diz se ``valor`` é um número real (bool não conta como número)."""
    return isinstance(valor, Real) and not isinstance(valor, bool)
