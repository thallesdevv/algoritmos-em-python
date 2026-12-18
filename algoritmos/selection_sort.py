"""Selection sort.

Divide a lista em duas partes: a inicial, já ordenada, e o restante. A cada
passo, procura o menor item da parte não ordenada e o troca de lugar com o
primeiro item dessa parte, que passa então a fazer parte da região ordenada.

Faz sempre o mesmo número de comparações, não importa a ordem da entrada, mas
realiza no máximo n - 1 trocas. Por isso é útil quando escrever na memória é
caro e comparar é barato. Não é estável: a troca pode passar um item à frente
de outro igual a ele.

Complexidade:
- tempo: O(n²) em todos os casos (melhor, médio e pior), com cerca de
  n²/2 comparações e no máximo n - 1 trocas;
- memória: O(n) nesta implementação, que devolve uma cópia ordenada
  (a ordenação em si é feita no lugar, com O(1) de memória extra).
"""

from collections.abc import Iterable
from typing import Any


def selection_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> selection_sort([64, 25, 12, 22, 11])
    [11, 12, 22, 25, 64]
    >>> selection_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> selection_sort([])
    []
    >>> selection_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> selection_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    resultado = list(itens)
    tamanho = len(resultado)

    for i in range(tamanho - 1):
        # Procura o índice do item que deve ocupar a posição i.
        escolhido = i
        for j in range(i + 1, tamanho):
            if decrescente:
                vem_antes = resultado[escolhido] < resultado[j]
            else:
                vem_antes = resultado[j] < resultado[escolhido]
            if vem_antes:
                escolhido = j
        if escolhido != i:
            resultado[i], resultado[escolhido] = resultado[escolhido], resultado[i]

    return resultado
