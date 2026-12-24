"""Maior subsequência comum (LCS, de longest common subsequence).

Encontra a maior sequência de elementos que aparece em duas sequências na mesma
ordem, mas não necessariamente em posições vizinhas. Por exemplo, "ace" é
subsequência de "abcde", embora não seja um trecho contínuo dela. É a ideia por
trás de ferramentas que comparam versões de um arquivo, como o diff.

Testar todas as subsequências custaria tempo exponencial. A programação dinâmica
compara prefixos: o tamanho da resposta para os i primeiros elementos de a e os
j primeiros de b é

- 1 mais a resposta para (i - 1, j - 1), se os últimos elementos são iguais;
- a maior entre as respostas para (i - 1, j) e (i, j - 1), se são diferentes.

Complexidade, sendo n e m os tamanhos das sequências:

- ``tamanho_da_maior_subsequencia_comum``: O(n * m) de tempo, O(min(n, m)) de
  memória.
- ``maior_subsequencia_comum``: O(n * m) de tempo e de memória, pois guarda a
  tabela inteira para reconstruir a subsequência.
"""

from collections.abc import Sequence
from typing import Any


def tamanho_da_maior_subsequencia_comum(a: Sequence[Any], b: Sequence[Any]) -> int:
    """Retorna o tamanho da maior subsequência comum entre ``a`` e ``b``.

    >>> tamanho_da_maior_subsequencia_comum("abcde", "ace")
    3
    >>> tamanho_da_maior_subsequencia_comum("abc", "xyz")
    0
    """
    # A linha guardada tem o tamanho da menor sequência.
    if len(b) > len(a):
        a, b = b, a
    anterior = [0] * (len(b) + 1)
    for item_a in a:
        atual = [0]
        for j, item_b in enumerate(b, start=1):
            if item_a == item_b:
                atual.append(anterior[j - 1] + 1)
            else:
                atual.append(max(anterior[j], atual[j - 1]))
        anterior = atual
    return anterior[-1]


def maior_subsequencia_comum(a: Sequence[Any], b: Sequence[Any]) -> list[Any]:
    """Retorna uma maior subsequência comum entre ``a`` e ``b``, como lista.

    Havendo mais de uma com o tamanho máximo, retorna uma delas.

    >>> maior_subsequencia_comum([1, 2, 3, 4, 5], [2, 9, 4, 5])
    [2, 4, 5]
    >>> "".join(maior_subsequencia_comum("abcde", "ace"))
    'ace'
    >>> maior_subsequencia_comum("abc", "")
    []
    """
    # tabela[i][j]: tamanho da resposta para a[:i] e b[:j].
    tabela = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, item_a in enumerate(a, start=1):
        for j, item_b in enumerate(b, start=1):
            if item_a == item_b:
                tabela[i][j] = tabela[i - 1][j - 1] + 1
            else:
                tabela[i][j] = max(tabela[i - 1][j], tabela[i][j - 1])

    # Do fim ao começo, refazendo as escolhas que levaram ao tamanho máximo.
    subsequencia = []
    i, j = len(a), len(b)
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            subsequencia.append(a[i - 1])
            i -= 1
            j -= 1
        elif tabela[i - 1][j] >= tabela[i][j - 1]:
            i -= 1
        else:
            j -= 1
    subsequencia.reverse()
    return subsequencia
