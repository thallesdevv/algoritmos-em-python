"""Bucket sort.

Ordenação por distribuição: o intervalo entre o menor e o maior valor é
dividido em ``k`` faixas de mesmo tamanho, os "baldes". Cada número vai para
o balde da faixa onde ele cai, cada balde é ordenado separadamente (aqui com
insertion sort, que é rápido para listas pequenas) e, por fim, os baldes são
concatenados em ordem.

Como a função que escolhe o balde é crescente no valor, todo item de um balde
é menor ou igual a todo item do balde seguinte, e a concatenação já sai
ordenada. A ideia funciona melhor quando os valores estão distribuídos de
forma aproximadamente uniforme: assim cada balde recebe poucos itens.

Esta implementação aceita números reais (``int`` e ``float``), inclusive
negativos, e é estável: itens iguais mantêm a ordem relativa da entrada.

Complexidade, com ``n`` itens e ``k`` baldes (por padrão ``k = n``):
- tempo: O(n + k) no caso médio com dados uniformes; O(n²) no pior caso,
  quando quase todos os itens caem no mesmo balde;
- memória: O(n + k), para os baldes e a lista de saída.
"""

import math
from collections.abc import Iterable
from numbers import Real


def _insertion_sort(balde: list[Real]) -> None:
    """Ordena ``balde`` no lugar, de forma estável."""
    for i in range(1, len(balde)):
        chave = balde[i]
        j = i - 1
        while j >= 0 and chave < balde[j]:
            balde[j + 1] = balde[j]
            j -= 1
        balde[j + 1] = chave


def bucket_sort(
    itens: Iterable[Real],
    quantidade_baldes: int | None = None,
    decrescente: bool = False,
) -> list[Real]:
    """Retorna uma nova lista com os números de ``itens`` ordenados.

    A entrada não é modificada. ``quantidade_baldes`` define quantos baldes
    usar (padrão: um por item). Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> bucket_sort([0.42, 0.32, 0.23, 0.52, 0.25, 0.47, 0.51])
    [0.23, 0.25, 0.32, 0.42, 0.47, 0.51, 0.52]
    >>> bucket_sort([29, -3, 25, 3, 49, 9, 37, 21, 43])
    [-3, 3, 9, 21, 25, 29, 37, 43, 49]
    >>> bucket_sort([5, 1, 4], decrescente=True)
    [5, 4, 1]
    >>> bucket_sort([])
    []
    >>> bucket_sort([1, "a"])
    Traceback (most recent call last):
        ...
    ValueError: bucket sort aceita apenas numeros reais
    >>> bucket_sort([3, 1], quantidade_baldes=0)
    Traceback (most recent call last):
        ...
    ValueError: quantidade_baldes deve ser um inteiro positivo
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")
    if quantidade_baldes is not None and (
        isinstance(quantidade_baldes, bool)
        or not isinstance(quantidade_baldes, int)
        or quantidade_baldes < 1
    ):
        raise ValueError("quantidade_baldes deve ser um inteiro positivo")

    numeros = list(itens)
    for numero in numeros:
        if isinstance(numero, bool) or not isinstance(numero, Real):
            raise ValueError("bucket sort aceita apenas numeros reais")
        if isinstance(numero, float) and not math.isfinite(numero):
            raise ValueError("bucket sort nao aceita NaN nem infinito")

    if len(numeros) < 2:
        return numeros

    minimo = maximo = numeros[0]
    for numero in numeros:
        if numero < minimo:
            minimo = numero
        if numero > maximo:
            maximo = numero

    if minimo == maximo:
        return numeros

    k = quantidade_baldes if quantidade_baldes is not None else len(numeros)
    baldes: list[list[Real]] = [[] for _ in range(k)]

    amplitude = maximo - minimo
    reduzir = isinstance(amplitude, float) and math.isinf(amplitude)
    for numero in numeros:
        if reduzir:
            # Evita estouro de float quando os extremos são enormes.
            fracao = (numero / 2 - minimo / 2) / (maximo / 2 - minimo / 2)
        else:
            fracao = (numero - minimo) / amplitude
        indice = int(fracao * (k - 1))
        indice = min(max(indice, 0), k - 1)
        baldes[indice].append(numero)

    resultado: list[Real] = []
    for balde in baldes:
        _insertion_sort(balde)
        resultado.extend(balde)

    if decrescente:
        # Inverte mantendo a estabilidade: grupos de iguais preservam a ordem.
        invertido: list[Real] = []
        fim = len(resultado)
        while fim > 0:
            inicio = fim - 1
            while inicio > 0 and resultado[inicio - 1] == resultado[fim - 1]:
                inicio -= 1
            invertido.extend(resultado[inicio:fim])
            fim = inicio
        return invertido

    return resultado
