"""Counting sort.

Ordena números inteiros sem comparar um item com outro: em vez disso, conta
quantas vezes cada valor aparece. O algoritmo tem três fases:

1. encontra o menor e o maior valor, para saber o tamanho do vetor de
   contagens (``maior - menor + 1``); o deslocamento pelo menor valor permite
   ordenar números negativos;
2. percorre a entrada somando 1 na posição ``valor - menor`` das contagens;
3. transforma as contagens em somas acumuladas, que dizem a posição final de
   cada valor, e coloca os itens na saída percorrendo a entrada de trás para
   frente.

Percorrer a entrada de trás para frente torna a ordenação estável: itens
iguais mantêm a ordem relativa. Essa propriedade é o que permite usar o
counting sort como passo interno do radix sort.

Só funciona com inteiros e compensa quando a amplitude ``k`` dos valores
(``maior - menor + 1``) não é muito maior que a quantidade ``n`` de itens.

Complexidade:
- tempo: O(n + k) no melhor, no médio e no pior caso;
- memória: O(n + k), para o vetor de contagens e a lista de saída.
"""

from collections.abc import Iterable


def contar_ocorrencias(itens: list[int], menor: int, maior: int) -> list[int]:
    """Retorna uma lista em que a posição ``i`` guarda quantas vezes o valor
    ``menor + i`` aparece em ``itens``.

    >>> contar_ocorrencias([3, 1, 3, 2], 1, 3)
    [1, 1, 2]
    >>> contar_ocorrencias([-1, 1, -1], -1, 1)
    [2, 0, 1]
    """
    contagens = [0] * (maior - menor + 1)
    for valor in itens:
        contagens[valor - menor] += 1
    return contagens


def counting_sort(itens: Iterable[int], decrescente: bool = False) -> list[int]:
    """Retorna uma nova lista com os inteiros de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> counting_sort([4, 2, 2, 8, 3, 3, 1])
    [1, 2, 2, 3, 3, 4, 8]
    >>> counting_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> counting_sort([])
    []
    >>> counting_sort([1, 2.5])
    Traceback (most recent call last):
        ...
    ValueError: counting sort so ordena inteiros: 2.5 nao e int
    >>> counting_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    valores = list(itens)
    for valor in valores:
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise ValueError(f"counting sort so ordena inteiros: {valor!r} nao e int")
    if not valores:
        return []

    menor = maior = valores[0]
    for valor in valores:
        if valor < menor:
            menor = valor
        elif valor > maior:
            maior = valor

    contagens = contar_ocorrencias(valores, menor, maior)
    if decrescente:
        contagens.reverse()

    # Soma acumulada: contagens[i] passa a ser a posição logo após o último
    # item com aquele valor na saída.
    for i in range(1, len(contagens)):
        contagens[i] += contagens[i - 1]

    resultado = [0] * len(valores)
    for valor in reversed(valores):
        indice = maior - valor if decrescente else valor - menor
        contagens[indice] -= 1
        resultado[contagens[indice]] = valor
    return resultado
