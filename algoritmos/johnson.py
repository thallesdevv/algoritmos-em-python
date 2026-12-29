"""Algoritmo de Johnson.

Encontra os caminhos de menor custo entre todos os pares de vértices de um grafo
dirigido, que pode ter pesos negativos, mas não ciclos negativos.

Rodar Dijkstra a partir de cada vértice seria rápido num grafo com poucas
arestas, mas Dijkstra não aceita pesos negativos. Johnson contorna isso mudando
os pesos sem mudar quais caminhos são os mais baratos:

1. cria-se um vértice virtual ligado a todos os outros com peso zero, e
   Bellman-Ford calcula o menor custo h(v) dele até cada vértice v (o potencial
   de v). É também nesse passo que um ciclo negativo é detectado;
2. cada aresta u -> v de peso p passa a pesar p + h(u) - h(v). Esse valor nunca é
   negativo, porque h(v) <= h(u) + p;
3. Dijkstra é executado a partir de cada vértice com os pesos novos.

Num caminho de i até j, os potenciais intermediários se cancelam e o custo muda
sempre em h(i) - h(j), qualquer que seja o caminho. Por isso, o mais barato com
os pesos novos também é o mais barato com os originais.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Um vértice que aparece apenas como vizinho, sem
chave própria, é tratado como um vértice sem saídas.

Com pesos fracionários, o arredondamento pode fazer um ciclo de peso zero parecer
levemente negativo. Prefira inteiros ou ``fractions.Fraction`` nesses casos.

Complexidade: O(V * (V + A) log V) de tempo e O(V² + A) de memória, sendo V o
número de vértices e A o número de arestas. Em grafos esparsos, é melhor que o
O(V³) de Floyd-Warshall.
"""

from collections.abc import Hashable, Mapping
from heapq import heappop, heappush
from math import inf
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _completar_grafo(grafo: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Retorna uma cópia do grafo em que todo vértice tem chave própria.

    Lança ``ValueError`` se algum peso for NaN ou infinito.
    """
    completo = {vertice: dict(vizinhos) for vertice, vizinhos in grafo.items()}
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if not -inf < peso < inf:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} -> {vizinho!r}: {peso!r}"
                )
            completo.setdefault(vizinho, {})
    return completo


def _calcular_potenciais(grafo: Mapping[V, Mapping[V, float]]) -> dict[V, float]:
    """Retorna o menor custo do vértice virtual até cada vértice (Bellman-Ford).

    Lança ``ValueError`` se o grafo tiver um ciclo negativo.
    """
    # Começar em zero equivale a já ter usado as arestas do vértice virtual.
    potenciais: dict[V, float] = {vertice: 0 for vertice in grafo}
    # Contando o virtual, são V + 1 vértices: V rodadas bastam para achar os
    # custos, e uma melhora na rodada extra só pode vir de um ciclo negativo.
    for _ in range(len(grafo) + 1):
        melhorou = False
        for vertice, vizinhos in grafo.items():
            for vizinho, peso in vizinhos.items():
                novo_custo = potenciais[vertice] + peso
                if novo_custo < potenciais[vizinho]:
                    potenciais[vizinho] = novo_custo
                    melhorou = True
        if not melhorou:
            return potenciais
    raise ValueError("o grafo tem um ciclo negativo")


def _dijkstra(
    grafo: Mapping[V, Mapping[V, float]], potenciais: Mapping[V, float], origem: V
) -> dict[V, float]:
    """Retorna o menor custo original de ``origem`` até cada vértice alcançável.

    A fila é ordenada pelos custos ajustados pelos potenciais. O custo original
    é somado em paralelo, o que dispensa desfazer o ajuste no final.
    """
    ajustados: dict[V, float] = {origem: 0}
    originais: dict[V, float] = {origem: 0}
    finalizados: set[V] = set()
    # O contador desempata custos iguais sem precisar comparar os vértices.
    contador = 0
    fila = [(0, contador, origem)]
    while fila:
        ajustado, _, atual = heappop(fila)
        if atual in finalizados:
            continue
        finalizados.add(atual)
        for vizinho, peso in grafo[atual].items():
            if vizinho in finalizados:
                continue
            novo_ajustado = ajustado + (peso + potenciais[atual] - potenciais[vizinho])
            if vizinho not in ajustados or novo_ajustado < ajustados[vizinho]:
                ajustados[vizinho] = novo_ajustado
                originais[vizinho] = originais[atual] + peso
                contador += 1
                heappush(fila, (novo_ajustado, contador, vizinho))
    return originais


def johnson(grafo: Mapping[V, Mapping[V, float]]) -> dict[V, dict[V, float]]:
    """Retorna o menor custo entre cada par de vértices.

    O custo de ``i`` até ``j`` fica em ``resultado[i][j]``. Pares sem caminho não
    aparecem no resultado. Lança ``ValueError`` se um peso for NaN ou infinito ou
    se o grafo tiver um ciclo negativo.

    >>> johnson({"a": {"b": 4, "c": 5}, "c": {"b": -3}})
    {'a': {'a': 0, 'b': 2, 'c': 5}, 'c': {'c': 0, 'b': -3}, 'b': {'b': 0}}
    >>> johnson({})
    {}
    >>> johnson({1: {2: 1}, 2: {1: -2}})
    Traceback (most recent call last):
        ...
    ValueError: o grafo tem um ciclo negativo
    """
    completo = _completar_grafo(grafo)
    potenciais = _calcular_potenciais(completo)
    return {origem: _dijkstra(completo, potenciais, origem) for origem in completo}
