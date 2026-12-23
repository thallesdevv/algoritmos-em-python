"""Busca em largura (BFS).

Percorre um grafo em camadas a partir de uma origem: primeiro os vizinhos
diretos, depois os vizinhos dos vizinhos e assim por diante. Uma fila guarda os
vértices descobertos que ainda não foram explorados. Como os vértices são
alcançados em ordem crescente de distância, o primeiro caminho encontrado até
um destino usa o menor número possível de arestas (em grafos sem pesos).

O grafo é um dicionário de listas de adjacência. Um vértice que aparece apenas
como vizinho, sem chave própria, é tratado como um vértice sem saídas.

Complexidade: O(V + A) de tempo e O(V) de memória, sendo V o número de
vértices e A o número de arestas.
"""

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _validar_vertice(grafo: Mapping[V, Iterable[V]], vertice: V) -> None:
    """Lança ``ValueError`` se ``vertice`` não aparecer no grafo."""
    if vertice in grafo:
        return
    if any(vertice in vizinhos for vizinhos in grafo.values()):
        return
    raise ValueError(f"vértice inexistente no grafo: {vertice!r}")


def bfs(grafo: Mapping[V, Iterable[V]], origem: V) -> list[V]:
    """Retorna os vértices alcançáveis de ``origem``, na ordem de visita.

    Lança ``ValueError`` se ``origem`` não existir no grafo.

    >>> bfs({"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}, "a")
    ['a', 'b', 'c', 'd']
    >>> bfs({1: [2], 2: [1], 3: []}, 1)
    [1, 2]
    """
    _validar_vertice(grafo, origem)
    visitados = {origem}
    ordem = []
    fila = deque([origem])
    while fila:
        atual = fila.popleft()
        ordem.append(atual)
        for vizinho in grafo.get(atual, ()):
            if vizinho not in visitados:
                visitados.add(vizinho)
                fila.append(vizinho)
    return ordem


def menor_caminho(
    grafo: Mapping[V, Iterable[V]], origem: V, destino: V
) -> list[V] | None:
    """Retorna um caminho com o menor número de arestas, ou None se não houver.

    Lança ``ValueError`` se ``origem`` ou ``destino`` não existir no grafo.

    >>> menor_caminho({1: [2, 3], 2: [4], 3: [5], 4: [5], 5: []}, 1, 5)
    [1, 3, 5]
    >>> menor_caminho({1: [2], 2: [], 3: []}, 1, 3) is None
    True
    """
    _validar_vertice(grafo, origem)
    _validar_vertice(grafo, destino)
    if origem == destino:
        return [origem]
    visitados = {origem}
    anterior: dict[V, V] = {}
    fila = deque([origem])
    while fila:
        atual = fila.popleft()
        for vizinho in grafo.get(atual, ()):
            if vizinho in visitados:
                continue
            visitados.add(vizinho)
            anterior[vizinho] = atual
            if vizinho == destino:
                return _reconstruir_caminho(anterior, destino)
            fila.append(vizinho)
    return None


def _reconstruir_caminho(anterior: Mapping[V, V], destino: V) -> list[V]:
    """Segue os antecessores do destino até a origem e inverte o resultado."""
    caminho = [destino]
    while caminho[-1] in anterior:
        caminho.append(anterior[caminho[-1]])
    caminho.reverse()
    return caminho
