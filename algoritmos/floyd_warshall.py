"""Algoritmo de Floyd-Warshall.

Encontra os caminhos de menor custo entre todos os pares de vértices de um grafo
dirigido, que pode ter pesos negativos.

A ideia é liberar os vértices, um de cada vez, como paradas intermediárias. Ao
liberar o vértice k, o menor custo de i até j passa a ser o menor entre o custo
já conhecido e o custo de ir de i até k e depois de k até j. Quando todos os
vértices foram liberados, os custos são os definitivos. Se o custo de um vértice
até ele mesmo ficar menor que zero, existe um ciclo negativo e o menor custo não
existe para os pares que passam por ele.

Diferente do Bellman-Ford, que parte de uma única origem, aqui um ciclo negativo
em qualquer parte do grafo é detectado.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Um vértice que aparece apenas como vizinho, sem
chave própria, é tratado como um vértice sem saídas.

Com pesos fracionários, o arredondamento pode fazer um ciclo de peso zero parecer
levemente negativo. Prefira inteiros ou ``fractions.Fraction`` nesses casos.

Complexidade: O(V³) de tempo e O(V²) de memória, sendo V o número de vértices.
"""

from collections.abc import Hashable, Mapping
from math import inf
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _explorar(
    grafo: Mapping[V, Mapping[V, float]],
) -> tuple[dict[V, dict[V, float]], dict[V, dict[V, V]]]:
    """Retorna os menores custos e o próximo passo de cada par de vértices.

    ``proximo[i][j]`` é o vértice que vem logo depois de ``i`` no caminho mais
    barato até ``j``. Pares sem caminho não aparecem em nenhum dos resultados.
    """
    distancias: dict[V, dict[V, float]] = {vertice: {vertice: 0} for vertice in grafo}
    proximo: dict[V, dict[V, V]] = {vertice: {} for vertice in grafo}
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if not -inf < peso < inf:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} -> {vizinho!r}: {peso!r}"
                )
            distancias.setdefault(vizinho, {vizinho: 0})
            proximo.setdefault(vizinho, {})
            if vizinho == vertice:
                # Um laço só importa se for negativo: ficar parado custa zero.
                if peso < 0:
                    raise ValueError("o grafo tem um ciclo negativo")
                continue
            distancias[vertice][vizinho] = peso
            proximo[vertice][vizinho] = vizinho

    for meio, saidas in distancias.items():
        for inicio, custos in distancias.items():
            if inicio == meio or meio not in custos:
                continue
            custo_ate_meio = custos[meio]
            for fim, custo_desde_meio in saidas.items():
                novo_custo = custo_ate_meio + custo_desde_meio
                if fim not in custos or novo_custo < custos[fim]:
                    if fim == inicio:
                        raise ValueError("o grafo tem um ciclo negativo")
                    custos[fim] = novo_custo
                    proximo[inicio][fim] = proximo[inicio][meio]
    return distancias, proximo


def floyd_warshall(grafo: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Retorna o menor custo entre cada par de vértices.

    O custo de ``i`` até ``j`` fica em ``resultado[i][j]``. Pares sem caminho não
    aparecem no resultado. Lança ``ValueError`` se um peso for NaN ou infinito ou
    se o grafo tiver um ciclo negativo.

    >>> floyd_warshall({"a": {"b": 4, "c": 5}, "c": {"b": -3}})
    {'a': {'a': 0, 'b': 2, 'c': 5}, 'c': {'c': 0, 'b': -3}, 'b': {'b': 0}}
    >>> floyd_warshall({})
    {}
    >>> floyd_warshall({1: {2: 1}, 2: {1: -2}})
    Traceback (most recent call last):
        ...
    ValueError: o grafo tem um ciclo negativo
    """
    distancias, _ = _explorar(grafo)
    return distancias


def caminho_minimo(
    grafo: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> tuple[float, list[V]] | None:
    """Retorna o custo e os vértices do caminho mais barato, ou None se não houver.

    Lança ``ValueError`` nos mesmos casos de ``floyd_warshall`` e também se
    ``origem`` ou ``destino`` não existir no grafo.

    >>> caminho_minimo({"a": {"b": 4, "c": 5}, "c": {"b": -3}}, "a", "b")
    (2, ['a', 'c', 'b'])
    >>> caminho_minimo({1: {2: 5}}, 2, 1) is None
    True
    """
    distancias, proximo = _explorar(grafo)
    for vertice in (origem, destino):
        if vertice not in distancias:
            raise ValueError(f"vértice inexistente no grafo: {vertice!r}")
    if destino not in distancias[origem]:
        return None
    caminho = [origem]
    while caminho[-1] != destino:
        caminho.append(proximo[caminho[-1]][destino])
    return distancias[origem][destino], caminho
