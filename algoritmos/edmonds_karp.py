"""Fluxo máximo pelo algoritmo de Edmonds-Karp.

Calcula quanto se consegue enviar de uma origem até um destino numa rede em que
cada aresta tem uma capacidade. O algoritmo mantém a rede residual, que guarda
quanto ainda cabe em cada aresta e quanto do fluxo já enviado pode ser desfeito.
A cada passo, uma busca em largura acha o caminho com menos arestas que ainda
tem folga, e o fluxo aumenta no valor do gargalo desse caminho. Quando não há
mais caminho, o fluxo é máximo.

Nesse momento, os vértices que a origem ainda alcança na rede residual definem
um corte mínimo: as arestas que saem desse conjunto têm capacidade total igual
ao fluxo máximo.

A rede é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: capacidade}``. Um vértice que aparece apenas como vizinho,
sem chave própria, é tratado como um vértice sem saídas.

Complexidade: O(V * A^2) de tempo e O(V + A) de memória, sendo V o número de
vértices e A o número de arestas.
"""

from collections import deque
from collections.abc import Hashable, Mapping
from math import inf
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _criar_residual(
    rede: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> dict[V, dict[V, float]]:
    """Valida a entrada e retorna a rede residual do fluxo nulo."""
    residual: dict[V, dict[V, float]] = {}
    for vertice, vizinhos in rede.items():
        residual.setdefault(vertice, {})
        for vizinho, capacidade in vizinhos.items():
            if not 0 <= capacidade < inf:
                raise ValueError(
                    f"capacidade inválida na aresta {vertice!r} -> {vizinho!r}: "
                    f"{capacidade!r}"
                )
            residual[vertice][vizinho] = capacidade
            # A aresta reversa permite desfazer o fluxo; se ela também existir na
            # rede, sua capacidade é gravada quando chegar a vez dela.
            residual.setdefault(vizinho, {}).setdefault(vertice, 0)
    for vertice in (origem, destino):
        if vertice not in residual:
            raise ValueError(f"vértice inexistente na rede: {vertice!r}")
    if origem == destino:
        raise ValueError("a origem e o destino devem ser diferentes")
    return residual


def _buscar_em_largura(
    residual: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> dict[V, V]:
    """Retorna o antecessor de cada vértice alcançado por arestas com folga.

    A origem aponta para si mesma. A busca para assim que encontra ``destino``.
    """
    anterior = {origem: origem}
    fila = deque([origem])
    while fila:
        atual = fila.popleft()
        for vizinho, folga in residual[atual].items():
            if folga > 0 and vizinho not in anterior:
                anterior[vizinho] = atual
                if vizinho == destino:
                    return anterior
                fila.append(vizinho)
    return anterior


def _maximizar(
    residual: dict[V, dict[V, float]], origem: V, destino: V
) -> tuple[float, set[V]]:
    """Esgota os caminhos aumentantes, alterando ``residual``.

    Retorna o fluxo total e os vértices que a origem ainda alcança no final.
    """
    total: float = 0
    while True:
        anterior = _buscar_em_largura(residual, origem, destino)
        if destino not in anterior:
            return total, set(anterior)
        caminho = []
        vertice = destino
        while vertice != origem:
            caminho.append((anterior[vertice], vertice))
            vertice = anterior[vertice]
        gargalo = min(residual[u][v] for u, v in caminho)
        for u, v in caminho:
            residual[u][v] -= gargalo
            residual[v][u] += gargalo
        total += gargalo


def edmonds_karp(
    rede: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> tuple[float, dict[tuple[V, V], float]]:
    """Retorna o fluxo máximo e quanto passa em cada aresta usada.

    As arestas sem fluxo não aparecem no resultado. Lança ``ValueError`` se
    ``origem`` ou ``destino`` não existir na rede, se os dois forem iguais ou se
    houver capacidade negativa, infinita ou NaN.

    >>> edmonds_karp({"s": {"a": 3, "b": 2}, "a": {"t": 2}, "b": {"t": 4}}, "s", "t")
    (4, {('s', 'a'): 2, ('s', 'b'): 2, ('a', 't'): 2, ('b', 't'): 2})
    >>> edmonds_karp({1: {2: 5}, 3: {2: 1}}, 1, 3)
    (0, {})
    """
    residual = _criar_residual(rede, origem, destino)
    total, _ = _maximizar(residual, origem, destino)
    fluxos = {
        (u, v): capacidade - residual[u][v]
        for u, vizinhos in rede.items()
        for v, capacidade in vizinhos.items()
        if capacidade > residual[u][v]
    }
    return total, fluxos


def corte_minimo(
    rede: Mapping[V, Mapping[V, float]], origem: V, destino: V
) -> tuple[float, list[tuple[V, V]]]:
    """Retorna a capacidade e as arestas de um corte mínimo.

    Remover essas arestas separa ``origem`` de ``destino`` com a menor perda de
    capacidade possível. Lança ``ValueError`` nos mesmos casos de
    ``edmonds_karp``.

    >>> corte_minimo({"s": {"a": 3, "b": 2}, "a": {"t": 2}, "b": {"t": 4}}, "s", "t")
    (4, [('s', 'b'), ('a', 't')])
    >>> corte_minimo({1: {2: 5}, 3: {2: 1}}, 1, 3)
    (0, [])
    """
    residual = _criar_residual(rede, origem, destino)
    total, alcancados = _maximizar(residual, origem, destino)
    arestas = [
        (u, v)
        for u, vizinhos in rede.items()
        for v, capacidade in vizinhos.items()
        if capacidade > 0 and u in alcancados and v not in alcancados
    ]
    return total, arestas
