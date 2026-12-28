"""Verificação de grafo bipartido.

Um grafo é bipartido quando os vértices podem ser separados em dois grupos sem
que nenhuma aresta ligue vértices do mesmo grupo. É o que permite, por exemplo,
dividir pessoas em duas equipes sem juntar rivais, ou tratar um problema como um
emparelhamento entre candidatos e vagas.

A ideia é colorir o grafo com duas cores. Uma busca em largura pinta o primeiro
vértice de cada parte do grafo, dá a cor oposta aos vizinhos dele e segue assim.
Se uma aresta ligar dois vértices já pintados da mesma cor, a divisão é
impossível.

Um grafo é bipartido se, e somente se, não tem ciclo de tamanho ímpar. Por isso,
quando a coloração falha, dá para mostrar o motivo: os dois vértices em conflito
estão no mesmo nível da busca, e os caminhos deles até o ancestral comum, somados
à aresta entre os dois, formam um ciclo ímpar.

O grafo é um dicionário em que cada vértice aponta para a coleção de seus
vizinhos. Como as arestas não têm direção, basta declarar cada uma em um dos
dois vértices. Um laço conta como um ciclo de tamanho 1.

Complexidade: O(V + A) de tempo e de memória, sendo V o número de vértices e A o
número de arestas.
"""

from collections import deque
from collections.abc import Collection, Hashable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _colorir(
    grafo: Mapping[V, Collection[V]],
) -> tuple[dict[V, int], dict[V, V], tuple[V, V] | None]:
    """Pinta o grafo com as cores 0 e 1 até terminar ou achar um conflito.

    Retorna a cor de cada vértice, o pai de cada um na busca e a aresta em
    conflito, ou ``None`` se não houver.

    >>> _colorir({1: [2]})
    ({1: 0, 2: 1}, {2: 1}, None)
    >>> _colorir({1: [1]})
    ({1: 0}, {}, (1, 1))
    """
    adjacencia: dict[V, list[V]] = {vertice: [] for vertice in grafo}
    for vertice, vizinhos in grafo.items():
        for vizinho in vizinhos:
            adjacencia[vertice].append(vizinho)
            adjacencia.setdefault(vizinho, []).append(vertice)

    cores: dict[V, int] = {}
    pai: dict[V, V] = {}
    for raiz in adjacencia:
        if raiz in cores:
            continue
        cores[raiz] = 0
        fila = deque([raiz])
        while fila:
            atual = fila.popleft()
            for vizinho in adjacencia[atual]:
                if vizinho not in cores:
                    cores[vizinho] = 1 - cores[atual]
                    pai[vizinho] = atual
                    fila.append(vizinho)
                elif cores[vizinho] == cores[atual]:
                    return cores, pai, (atual, vizinho)
    return cores, pai, None


def dividir_em_dois_grupos(
    grafo: Mapping[V, Collection[V]],
) -> tuple[list[V], list[V]] | None:
    """Retorna os dois grupos de um grafo bipartido, ou ``None`` se ele não for.

    O primeiro vértice de cada parte desconexa vai para o primeiro grupo. Cada
    grupo segue a ordem de visita da busca em largura.

    >>> dividir_em_dois_grupos({1: [2, 4], 3: [2, 4]})
    ([1, 3], [2, 4])
    >>> dividir_em_dois_grupos({"a": ["b"], "b": ["c"], "c": ["a"]}) is None
    True
    """
    cores, _, conflito = _colorir(grafo)
    if conflito is not None:
        return None
    grupos: tuple[list[V], list[V]] = ([], [])
    for vertice, cor in cores.items():
        grupos[cor].append(vertice)
    return grupos


def eh_bipartido(grafo: Mapping[V, Collection[V]]) -> bool:
    """Diz se o grafo é bipartido.

    >>> eh_bipartido({1: [2], 2: [3], 3: [4], 4: [1]})
    True
    >>> eh_bipartido({1: [2], 2: [3], 3: [1]})
    False
    """
    return _colorir(grafo)[2] is None


def encontrar_ciclo_impar(grafo: Mapping[V, Collection[V]]) -> list[V] | None:
    """Retorna um ciclo ímpar, a prova de que o grafo não é bipartido.

    Os vértices saem na ordem do ciclo, e o último se liga ao primeiro. Se o
    grafo for bipartido, retorna ``None``.

    >>> encontrar_ciclo_impar({1: [2], 2: [3], 3: [1]})
    [2, 1, 3]
    >>> encontrar_ciclo_impar({1: [2], 2: [3]}) is None
    True
    """
    _, pai, conflito = _colorir(grafo)
    if conflito is None:
        return None
    # Os dois estão no mesmo nível, então subir um passo de cada vez em ambos os
    # lados faz os caminhos se encontrarem no ancestral comum mais próximo.
    a, b = conflito
    ida: list[V] = []
    volta: list[V] = []
    while a != b:
        ida.append(a)
        volta.append(b)
        a, b = pai[a], pai[b]
    return ida + [a] + volta[::-1]
