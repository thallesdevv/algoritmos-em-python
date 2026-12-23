"""Ordenação topológica.

Coloca os vértices de um grafo dirigido numa ordem em que toda aresta aponta
para a frente: se existe a aresta ``a -> b``, então ``a`` vem antes de ``b``. É
o que se usa para ordenar tarefas que dependem umas das outras. Essa ordem só
existe quando o grafo não tem ciclos.

O algoritmo de Kahn conta quantas arestas chegam a cada vértice e começa pelos
que não recebem nenhuma. Ao colocar um vértice na ordem, desconta as arestas que
saem dele, e os vizinhos cuja contagem chega a zero ficam liberados. Se sobrarem
vértices sem liberar, há um ciclo.

O grafo é um dicionário em que cada vértice aponta para a coleção de seus
vizinhos. Um vértice que aparece apenas como vizinho, sem chave própria, é
tratado como um vértice sem saídas.

Complexidade: O(V + A) de tempo e O(V) de memória, sendo V o número de vértices
e A o número de arestas.
"""

from collections import deque
from collections.abc import Collection, Hashable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _contar_entradas(grafo: Mapping[V, Collection[V]]) -> dict[V, int]:
    """Retorna quantas arestas chegam a cada vértice do grafo."""
    entradas = {vertice: 0 for vertice in grafo}
    for vizinhos in grafo.values():
        for vizinho in vizinhos:
            entradas[vizinho] = entradas.get(vizinho, 0) + 1
    return entradas


def ordenacao_topologica(grafo: Mapping[V, Collection[V]]) -> list[V]:
    """Retorna os vértices numa ordem que respeita a direção de todas as arestas.

    Quando há mais de uma ordem válida, os vértices saem na ordem em que são
    liberados. Lança ``ValueError`` se o grafo tiver um ciclo.

    >>> ordenacao_topologica({"meia": ["sapato"], "calça": ["sapato", "cinto"]})
    ['meia', 'calça', 'sapato', 'cinto']
    >>> ordenacao_topologica({3: [1], 1: [2], 2: []})
    [3, 1, 2]
    >>> ordenacao_topologica({1: [2], 2: [1]})
    Traceback (most recent call last):
        ...
    ValueError: o grafo tem um ciclo
    """
    entradas = _contar_entradas(grafo)
    liberados = deque(vertice for vertice, total in entradas.items() if total == 0)
    ordem: list[V] = []
    while liberados:
        atual = liberados.popleft()
        ordem.append(atual)
        for vizinho in grafo.get(atual, ()):
            entradas[vizinho] -= 1
            if entradas[vizinho] == 0:
                liberados.append(vizinho)
    if len(ordem) != len(entradas):
        raise ValueError("o grafo tem um ciclo")
    return ordem
