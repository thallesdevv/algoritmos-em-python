"""Busca em profundidade (DFS).

Percorre um grafo seguindo cada caminho o mais longe possível antes de voltar
e tentar o próximo vizinho. A versão recursiva usa a própria pilha de chamadas
para saber por onde voltar. A iterativa mantém essa pilha de forma explícita e,
por isso, funciona também em grafos profundos, que estourariam o limite de
recursão do Python. As duas visitam os vértices na mesma ordem.

O grafo é um dicionário de listas de adjacência. Um vértice que aparece apenas
como vizinho, sem chave própria, é tratado como um vértice sem saídas.

Complexidade: O(V + A) de tempo e O(V) de memória, sendo V o número de
vértices e A o número de arestas.
"""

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


def dfs(grafo: Mapping[V, Iterable[V]], origem: V) -> list[V]:
    """Retorna os vértices alcançáveis de ``origem``, na ordem de visita.

    Versão iterativa. Lança ``ValueError`` se ``origem`` não existir no grafo.

    >>> dfs({"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}, "a")
    ['a', 'b', 'd', 'c']
    >>> dfs({1: [2], 2: [1], 3: []}, 1)
    [1, 2]
    """
    _validar_vertice(grafo, origem)
    visitados = {origem}
    ordem = [origem]
    # Cada iterador lembra quais vizinhos do vértice ainda faltam explorar.
    pilha = [iter(grafo.get(origem, ()))]
    while pilha:
        for vizinho in pilha[-1]:
            if vizinho not in visitados:
                visitados.add(vizinho)
                ordem.append(vizinho)
                pilha.append(iter(grafo.get(vizinho, ())))
                break
        else:
            pilha.pop()
    return ordem


def dfs_recursiva(grafo: Mapping[V, Iterable[V]], origem: V) -> list[V]:
    """Retorna o mesmo que ``dfs``, usando recursão.

    Lança ``ValueError`` se ``origem`` não existir no grafo. Caminhos muito
    longos podem causar ``RecursionError``; nesse caso, use ``dfs``.

    >>> dfs_recursiva({"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}, "a")
    ['a', 'b', 'd', 'c']
    >>> dfs_recursiva({1: []}, 1)
    [1]
    """
    _validar_vertice(grafo, origem)
    visitados: set[V] = set()
    ordem: list[V] = []

    def visitar(vertice: V) -> None:
        visitados.add(vertice)
        ordem.append(vertice)
        for vizinho in grafo.get(vertice, ()):
            if vizinho not in visitados:
                visitar(vizinho)

    visitar(origem)
    return ordem
