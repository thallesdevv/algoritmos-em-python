"""Soma máxima de subarray (Kadane).

Encontra o trecho contíguo e não vazio de uma sequência cuja soma é a maior
possível. Para cada posição, a melhor soma que termina ali é o próprio valor
sozinho ou o valor somado à melhor soma que termina na posição anterior. Se a
soma acumulada for negativa, ela só atrapalha, então o trecho recomeça.

Complexidade: O(n) de tempo, O(1) de memória (``subarray_maximo`` usa ainda
a memória da cópia do trecho retornado).
"""

from collections.abc import Sequence


def intervalo_maximo(numeros: Sequence[float]) -> tuple[float, int, int]:
    """Retorna ``(soma, inicio, fim)`` do subarray de soma máxima.

    O intervalo inclui ``inicio`` e exclui ``fim``, como nas fatias do Python.
    Em caso de empate, vale o primeiro trecho encontrado da esquerda para a
    direita. Lança ValueError se ``numeros`` estiver vazia.

    >>> intervalo_maximo([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    (6, 3, 7)
    >>> intervalo_maximo([-3, -1, -2])
    (-1, 1, 2)
    """
    if len(numeros) == 0:
        raise ValueError("a sequência não pode ser vazia")

    soma_atual = melhor_soma = numeros[0]
    inicio_atual = melhor_inicio = 0
    melhor_fim = 1
    for indice in range(1, len(numeros)):
        if soma_atual < 0:
            soma_atual = numeros[indice]
            inicio_atual = indice
        else:
            soma_atual += numeros[indice]
        if soma_atual > melhor_soma:
            melhor_soma = soma_atual
            melhor_inicio = inicio_atual
            melhor_fim = indice + 1
    return melhor_soma, melhor_inicio, melhor_fim


def soma_maxima(numeros: Sequence[float]) -> float:
    """Retorna a maior soma de um subarray não vazio de ``numeros``.

    >>> soma_maxima([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    6
    >>> soma_maxima([5, -9, 3])
    5
    """
    return intervalo_maximo(numeros)[0]


def subarray_maximo(numeros: Sequence[float]) -> list[float]:
    """Retorna os elementos do subarray de soma máxima.

    >>> subarray_maximo([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    [4, -1, 2, 1]
    >>> subarray_maximo([1, 2, 3])
    [1, 2, 3]
    """
    _, inicio, fim = intervalo_maximo(numeros)
    return list(numeros[inicio:fim])
