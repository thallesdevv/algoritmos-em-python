"""Algoritmo de Bellman-Ford.

Encontra os caminhos de menor custo a partir de uma origem num grafo dirigido
que pode ter pesos negativos, caso em que o algoritmo de Dijkstra não funciona.

A ideia é relaxar todas as arestas repetidas vezes: se chegar a um vértice
passando pela aresta sai mais barato do que o custo conhecido, o custo é
atualizado. Um caminho mínimo sem ciclos tem no máximo V - 1 arestas, então
V - 1 rodadas bastam. Se uma rodada extra ainda melhorar algum custo, existe um
ciclo de peso total negativo alcançável a partir da origem: cada volta nele
barateia o caminho, e o menor custo não existe.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Um vértice que aparece apenas como vizinho, sem
chave própria, é tratado como um vértice sem saídas.

Com pesos fracionários, o arredondamento pode fazer um ciclo de peso zero parecer
levemente negativo. Prefira inteiros ou ``fractions.Fraction`` nesses casos.

Complexidade: O(V * A) de tempo e O(V + A) de memória, sendo V o número de
vértices e A o número de arestas. O laço para mais cedo se uma rodada não
melhorar nenhum custo.
"""

from collections.abc import Hashable, Mapping
from math import inf
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _listar_arestas(grafo: Mapping[V, Mapping[V, float]]) -> list[tuple[V, V, float]]:
    """Retorna as arestas como ``(origem, destino, peso)``.

    Lança ``ValueError`` se algum peso for NaN ou infinito.
    """
    arestas = []
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if not -inf < peso < inf:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} -> {vizinho!r}: {peso!r}"
                )
            arestas.append((vertice, vizinho, peso))
    return arestas


def _explorar(
    grafo: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> tuple[dict[V, float], dict[V, V]]:
    """Retorna os menores custos e o antecessor de cada vértice alcançado.

    Lança ``ValueError`` se um peso for inválido, se ``origem`` ou ``destino``
    não existir no grafo ou se houver ciclo negativo alcançável.
    """
    arestas = _listar_arestas(grafo)
    vertices = set(grafo) | {vizinho for _, vizinho, _ in arestas}
    for vertice in (origem, destino):
        if vertice not in vertices:
            raise ValueError(f"vértice inexistente no grafo: {vertice!r}")

    distancias: dict[V, float] = {origem: 0}
    anterior: dict[V, V] = {}
    # São V - 1 rodadas para achar os custos e mais uma para detectar ciclos.
    for _ in range(len(vertices)):
        melhorou = False
        for inicio, fim, peso in arestas:
            if inicio not in distancias:
                continue
            nova_distancia = distancias[inicio] + peso
            if fim not in distancias or nova_distancia < distancias[fim]:
                distancias[fim] = nova_distancia
                anterior[fim] = inicio
                melhorou = True
        if not melhorou:
            return distancias, anterior
    raise ValueError("o grafo tem um ciclo negativo alcançável a partir da origem")


def bellman_ford(grafo: Mapping[V, Mapping[V, float]], origem: V) -> dict[V, float]:
    """Retorna o menor custo de ``origem`` até cada vértice alcançável.

    Vértices inalcançáveis não aparecem no resultado. Lança ``ValueError`` se
    ``origem`` não existir no grafo, se um peso for NaN ou infinito ou se houver
    um ciclo negativo alcançável a partir de ``origem``.

    >>> bellman_ford({"a": {"b": 4, "c": 5}, "c": {"b": -3}}, "a")
    {'a': 0, 'b': 2, 'c': 5}
    >>> bellman_ford({1: {2: 5}, 3: {1: -1}}, 1)
    {1: 0, 2: 5}
    >>> bellman_ford({1: {2: 1}, 2: {1: -2}}, 1)
    Traceback (most recent call last):
        ...
    ValueError: o grafo tem um ciclo negativo alcançável a partir da origem
    """
    distancias, _ = _explorar(grafo, origem, origem)
    return distancias


def caminho_minimo(
    grafo: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> tuple[float, list[V]] | None:
    """Retorna o custo e os vértices do caminho mais barato, ou None se não houver.

    Lança ``ValueError`` nos mesmos casos de ``bellman_ford`` e também se
    ``destino`` não existir no grafo.

    >>> caminho_minimo({"a": {"b": 4, "c": 5}, "c": {"b": -3}}, "a", "b")
    (2, ['a', 'c', 'b'])
    >>> caminho_minimo({1: {2: 5}}, 2, 1) is None
    True
    """
    distancias, anterior = _explorar(grafo, origem, destino)
    if destino not in distancias:
        return None
    caminho = [destino]
    while caminho[-1] in anterior:
        caminho.append(anterior[caminho[-1]])
    caminho.reverse()
    return distancias[destino], caminho
