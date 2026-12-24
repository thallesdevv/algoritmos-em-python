"""Detecção de ciclo em grafos.

Descobre se um grafo tem um ciclo, isto é, um caminho que sai de um vértice e
volta a ele sem repetir arestas, e mostra um dos ciclos encontrados.

As duas versões usam busca em profundidade:

- Grafo dirigido: cada vértice está em um de três estados: não visitado, aberto
  (faz parte do caminho atual) ou fechado (já foi todo explorado). Uma aresta que
  leva a um vértice aberto volta para o próprio caminho e fecha um ciclo. Chegar
  a um vértice fechado não é problema: são só dois caminhos para o mesmo lugar.
- Grafo não dirigido: toda aresta pode ser percorrida de volta, então a aresta
  usada para chegar ao vértice é ignorada. Qualquer outra aresta que leve a um
  vértice já visitado fecha um ciclo.

A busca é iterativa, para não esbarrar no limite de recursão do Python em grafos
profundos.

O grafo é um dicionário em que cada vértice aponta para os seus vizinhos. No
dirigido, um vértice que aparece apenas como vizinho, sem chave própria, é
tratado como um vértice sem saídas. No não dirigido, cada aresta precisa aparecer
nos dois vértices. Vizinhos repetidos contam como uma única aresta.

Complexidade: O(V + A) de tempo e de memória, sendo V o número de vértices e A o
de arestas.
"""

from collections.abc import Hashable, Iterable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def ciclo_dirigido(grafo: Mapping[V, Iterable[V]]) -> list[V] | None:
    """Retorna um ciclo do grafo dirigido, ou None se não houver.

    O ciclo é a lista de vértices na ordem das arestas, com o primeiro vértice
    repetido no fim.

    >>> ciclo_dirigido({"a": ["b"], "b": ["c"], "c": ["a"]})
    ['a', 'b', 'c', 'a']
    >>> ciclo_dirigido({"a": ["b", "c"], "b": ["c"]}) is None
    True
    """
    fechados: set[V] = set()
    for inicio in grafo:
        if inicio in fechados:
            continue
        caminho = [inicio]
        abertos = {inicio}
        pendentes = [iter(grafo[inicio])]
        while caminho:
            for vizinho in pendentes[-1]:
                if vizinho in abertos:
                    return caminho[caminho.index(vizinho) :] + [vizinho]
                if vizinho not in fechados:
                    caminho.append(vizinho)
                    abertos.add(vizinho)
                    pendentes.append(iter(grafo.get(vizinho, ())))
                    break
            else:
                # Todos os vizinhos foram explorados: nenhum ciclo passa por aqui.
                pendentes.pop()
                vertice = caminho.pop()
                abertos.remove(vertice)
                fechados.add(vertice)
    return None


def ciclo_nao_dirigido(grafo: Mapping[V, Iterable[V]]) -> list[V] | None:
    """Retorna um ciclo do grafo não dirigido, ou None se não houver.

    O formato do resultado é o mesmo de ``ciclo_dirigido``. Um laço (aresta de um
    vértice para ele mesmo) é um ciclo. Lança ``ValueError`` se uma aresta
    aparecer em apenas um dos seus vértices.

    >>> ciclo_nao_dirigido({1: [2, 3], 2: [1, 3], 3: [1, 2]})
    [1, 2, 3, 1]
    >>> ciclo_nao_dirigido({1: [2], 2: [1]}) is None
    True
    >>> ciclo_nao_dirigido({1: [2], 2: []})
    Traceback (most recent call last):
        ...
    ValueError: a aresta 1 - 2 não aparece nos dois vértices
    """
    # Dicionários em vez de conjuntos, para preservar a ordem dos vizinhos.
    adjacencia = {
        vertice: dict.fromkeys(vizinhos) for vertice, vizinhos in grafo.items()
    }
    for vertice, vizinhos in adjacencia.items():
        for vizinho in vizinhos:
            if vertice not in adjacencia.get(vizinho, ()):
                raise ValueError(
                    f"a aresta {vertice!r} - {vizinho!r} não aparece nos dois vértices"
                )

    visitados: set[V] = set()
    for inicio in adjacencia:
        if inicio in visitados:
            continue
        visitados.add(inicio)
        caminho = [inicio]
        pendentes = [iter(adjacencia[inicio])]
        while caminho:
            for vizinho in pendentes[-1]:
                if len(caminho) > 1 and vizinho == caminho[-2]:
                    continue
                if vizinho in visitados:
                    # Sem ciclos até aqui, o vizinho só pode estar no caminho atual.
                    return caminho[caminho.index(vizinho) :] + [vizinho]
                visitados.add(vizinho)
                caminho.append(vizinho)
                pendentes.append(iter(adjacencia[vizinho]))
                break
            else:
                pendentes.pop()
                caminho.pop()
    return None


def tem_ciclo(grafo: Mapping[V, Iterable[V]], dirigido: bool = True) -> bool:
    """Diz se o grafo tem pelo menos um ciclo.

    >>> tem_ciclo({"a": ["b"], "b": ["a"]})
    True
    >>> tem_ciclo({"a": ["b"], "b": ["a"]}, dirigido=False)
    False
    """
    ciclo = ciclo_dirigido(grafo) if dirigido else ciclo_nao_dirigido(grafo)
    return ciclo is not None
