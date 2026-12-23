"""Algoritmo de Kruskal.

Encontra uma árvore geradora mínima: o conjunto de arestas de menor custo total
que mantém conectados todos os vértices de um grafo não dirigido. É o que se usa
para ligar pontos de uma rede gastando o mínimo de cabo, por exemplo.

As arestas são examinadas da mais barata para a mais cara. Cada uma entra no
resultado se ligar dois grupos de vértices ainda separados e é descartada se
fechar um ciclo. Um Union-Find responde rapidamente em que grupo cada vértice
está. Se o grafo for desconexo, o resultado é uma floresta geradora mínima, com
uma árvore para cada componente.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Como as arestas não têm direção, basta declarar cada
uma em um dos dois vértices. Pesos negativos são aceitos.

Complexidade: O(V + A log A) de tempo e O(V + A) de memória, sendo V o número de
vértices e A o número de arestas. A ordenação das arestas domina o custo.
"""

from collections.abc import Hashable, Mapping
from typing import TypeVar

from algoritmos.union_find import UnionFind

V = TypeVar("V", bound=Hashable)


def _listar_arestas(grafo: Mapping[V, Mapping[V, float]]) -> list[tuple[V, V, float]]:
    """Retorna as arestas do grafo no formato ``(a, b, peso)``.

    Uma aresta declarada nos dois vértices aparece duas vezes. Lança
    ``ValueError`` se os dois pesos forem diferentes ou se algum for NaN.
    """
    arestas = []
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if peso != peso:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} - {vizinho!r}: {peso!r}"
                )
            if grafo.get(vizinho, {}).get(vertice, peso) != peso:
                raise ValueError(
                    f"pesos diferentes para a aresta {vertice!r} - {vizinho!r}"
                )
            arestas.append((vertice, vizinho, peso))
    return arestas


def kruskal(
    grafo: Mapping[V, Mapping[V, float]],
) -> tuple[float, list[tuple[V, V, float]]]:
    """Retorna o custo total e as arestas de uma árvore geradora mínima.

    As arestas saem no formato ``(a, b, peso)``, da mais barata para a mais cara.
    Em caso de empate, vale a ordem em que aparecem no grafo. Lança
    ``ValueError`` se um peso for NaN ou se a mesma aresta for declarada nos dois
    vértices com pesos diferentes.

    >>> kruskal({"a": {"b": 4, "c": 1}, "b": {"c": 2}})
    (3, [('a', 'c', 1), ('b', 'c', 2)])
    >>> kruskal({1: {2: 5}, 3: {4: 7}})
    (12, [(1, 2, 5), (3, 4, 7)])
    >>> kruskal({1: {2: 5}, 2: {1: 6}})
    Traceback (most recent call last):
        ...
    ValueError: pesos diferentes para a aresta 1 - 2
    """
    arestas = _listar_arestas(grafo)
    grupos = UnionFind(grafo)
    for _, vizinho, _ in arestas:
        grupos.adicionar(vizinho)

    custo_total: float = 0
    escolhidas: list[tuple[V, V, float]] = []
    for a, b, peso in sorted(arestas, key=lambda aresta: aresta[2]):
        if grupos.unir(a, b):
            escolhidas.append((a, b, peso))
            custo_total += peso
    return custo_total, escolhidas
