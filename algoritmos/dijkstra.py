"""Algoritmo de Dijkstra.

Encontra os caminhos de menor custo a partir de uma origem num grafo com pesos
não negativos. Uma fila de prioridade fornece sempre o vértice pendente mais
próximo da origem. Como nenhum peso é negativo, um desvio por outro vértice não
pode baratear esse custo, que passa a ser definitivo. As arestas que saem dele
são então usadas para melhorar os custos dos vizinhos.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Um vértice que aparece apenas como vizinho, sem
chave própria, é tratado como um vértice sem saídas.

Complexidade: O((V + A) log V) de tempo e O(V + A) de memória, sendo V o número
de vértices e A o número de arestas. A memória inclui as entradas antigas que
ficam na fila de prioridade até serem descartadas.
"""

from collections.abc import Hashable, Mapping
from heapq import heappop, heappush
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _validar_grafo(grafo: Mapping[V, Mapping[V, float]]) -> None:
    """Lança ``ValueError`` se alguma aresta tiver peso negativo ou NaN."""
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if not peso >= 0:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} -> {vizinho!r}: {peso!r}"
                )


def _validar_vertice(grafo: Mapping[V, Mapping[V, float]], vertice: V) -> None:
    """Lança ``ValueError`` se ``vertice`` não aparecer no grafo."""
    if vertice in grafo:
        return
    if any(vertice in vizinhos for vizinhos in grafo.values()):
        return
    raise ValueError(f"vértice inexistente no grafo: {vertice!r}")


def _explorar(
    grafo: Mapping[V, Mapping[V, float]], origem: V
) -> tuple[dict[V, float], dict[V, V]]:
    """Retorna os menores custos e o antecessor de cada vértice alcançado."""
    distancias: dict[V, float] = {origem: 0}
    anterior: dict[V, V] = {}
    finalizados: set[V] = set()
    # O contador desempata custos iguais sem precisar comparar os vértices.
    contador = 0
    fila = [(0, contador, origem)]
    while fila:
        distancia, _, atual = heappop(fila)
        if atual in finalizados:
            continue
        finalizados.add(atual)
        for vizinho, peso in grafo.get(atual, {}).items():
            nova_distancia = distancia + peso
            if vizinho not in distancias or nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia
                anterior[vizinho] = atual
                contador += 1
                heappush(fila, (nova_distancia, contador, vizinho))
    return distancias, anterior


def dijkstra(grafo: Mapping[V, Mapping[V, float]], origem: V) -> dict[V, float]:
    """Retorna o menor custo de ``origem`` até cada vértice alcançável.

    Vértices inalcançáveis não aparecem no resultado. Lança ``ValueError`` se
    ``origem`` não existir no grafo ou se houver peso negativo.

    >>> dijkstra({"a": {"b": 4, "c": 1}, "b": {}, "c": {"b": 2}}, "a")
    {'a': 0, 'b': 3, 'c': 1}
    >>> dijkstra({1: {2: 5}, 2: {}, 3: {1: 1}}, 1)
    {1: 0, 2: 5}
    """
    _validar_grafo(grafo)
    _validar_vertice(grafo, origem)
    distancias, _ = _explorar(grafo, origem)
    return distancias


def caminho_mais_barato(
    grafo: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> tuple[float, list[V]] | None:
    """Retorna o custo e os vértices do caminho mais barato, ou None se não houver.

    Lança ``ValueError`` se ``origem`` ou ``destino`` não existir no grafo ou se
    houver peso negativo.

    >>> caminho_mais_barato({"a": {"b": 4, "c": 1}, "b": {}, "c": {"b": 2}}, "a", "b")
    (3, ['a', 'c', 'b'])
    >>> caminho_mais_barato({1: {2: 5}, 2: {}}, 2, 1) is None
    True
    """
    _validar_grafo(grafo)
    _validar_vertice(grafo, origem)
    _validar_vertice(grafo, destino)
    distancias, anterior = _explorar(grafo, origem)
    if destino not in distancias:
        return None
    caminho = [destino]
    while caminho[-1] in anterior:
        caminho.append(anterior[caminho[-1]])
    caminho.reverse()
    return distancias[destino], caminho
