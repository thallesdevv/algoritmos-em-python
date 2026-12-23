"""Algoritmo de Prim.

Encontra uma árvore geradora mínima: o conjunto de arestas de menor custo total
que mantém conectados todos os vértices de um grafo não dirigido.

A árvore começa com um único vértice e cresce uma aresta por vez, sempre pela
mais barata entre as que ligam um vértice já alcançado a um que ainda está de
fora. Um heap mínimo guarda as arestas candidatas. É essa a diferença para o
algoritmo de Kruskal, que ordena todas as arestas e vai unindo grupos separados.
Se o grafo for desconexo, o processo recomeça em cada componente e o resultado é
uma floresta geradora mínima.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Como as arestas não têm direção, basta declarar cada
uma em um dos dois vértices. Pesos negativos são aceitos.

Complexidade: O(V + A log A) de tempo e O(V + A) de memória, sendo V o número de
vértices e A o número de arestas. As operações no heap dominam o custo.
"""

from collections.abc import Hashable, Mapping
from heapq import heappop, heappush
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _montar_adjacencias(grafo: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Retorna uma cópia do grafo com cada aresta presente nos dois vértices.

    Lança ``ValueError`` se um peso for NaN ou se a mesma aresta tiver pesos
    diferentes em cada vértice.
    """
    adjacencias: dict[V, dict[V, float]] = {vertice: {} for vertice in grafo}
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if peso != peso:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} - {vizinho!r}: {peso!r}"
                )
            if adjacencias[vertice].get(vizinho, peso) != peso:
                raise ValueError(
                    f"pesos diferentes para a aresta {vizinho!r} - {vertice!r}"
                )
            adjacencias[vertice][vizinho] = peso
            adjacencias.setdefault(vizinho, {})[vertice] = peso
    return adjacencias


def prim(
    grafo: Mapping[V, Mapping[V, float]],
) -> tuple[float, list[tuple[V, V, float]]]:
    """Retorna o custo total e as arestas de uma árvore geradora mínima.

    A busca parte do primeiro vértice do grafo. As arestas saem no formato
    ``(a, b, peso)``, na ordem em que entraram na árvore, sendo ``a`` o vértice
    que já fazia parte dela. Lança ``ValueError`` se um peso for NaN ou se a
    mesma aresta for declarada nos dois vértices com pesos diferentes.

    >>> prim({"a": {"b": 4, "c": 1}, "b": {"c": 2}})
    (3, [('a', 'c', 1), ('c', 'b', 2)])
    >>> prim({1: {2: 5}, 3: {4: 7}})
    (12, [(1, 2, 5), (3, 4, 7)])
    >>> prim({1: {2: 5}, 2: {1: 6}})
    Traceback (most recent call last):
        ...
    ValueError: pesos diferentes para a aresta 1 - 2
    """
    adjacencias = _montar_adjacencias(grafo)
    alcancados: set[V] = set()
    custo_total: float = 0
    escolhidas: list[tuple[V, V, float]] = []
    # A ordem de chegada desempata pesos iguais sem comparar os vértices.
    ordem = 0

    for inicio in adjacencias:
        if inicio in alcancados:
            continue
        alcancados.add(inicio)
        candidatas: list[tuple[float, int, V, V]] = []
        atual = inicio
        while True:
            for vizinho, peso in adjacencias[atual].items():
                if vizinho not in alcancados:
                    heappush(candidatas, (peso, ordem, atual, vizinho))
                    ordem += 1
            # Descarta arestas cujo destino foi alcançado por outro caminho.
            while candidatas and candidatas[0][3] in alcancados:
                heappop(candidatas)
            if not candidatas:
                break
            peso, _, origem, atual = heappop(candidatas)
            alcancados.add(atual)
            escolhidas.append((origem, atual, peso))
            custo_total += peso
    return custo_total, escolhidas
