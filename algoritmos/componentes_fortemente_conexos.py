"""Componentes fortemente conexos (algoritmo de Tarjan).

Num grafo dirigido, um componente fortemente conexo é um grupo máximo de
vértices em que, de qualquer um deles, dá para chegar a todos os outros. Serve
para achar dependências circulares entre módulos, grupos de páginas que se
citam mutuamente e para resolver o problema 2-SAT.

O algoritmo de Tarjan faz uma única busca em profundidade. Cada vértice recebe
um número pela ordem de visita e entra numa pilha. Também guarda o menor número
que consegue alcançar entre os vértices ainda na pilha. Se, ao terminar um
vértice, esse menor número for o dele próprio, ele é a raiz de um componente:
tudo o que está acima dele na pilha, junto com ele, forma o grupo.

A busca usa uma pilha explícita em vez de recursão, para não esbarrar no limite
de recursão do Python em grafos profundos.

O grafo é um dicionário em que cada vértice aponta para a coleção de seus
vizinhos. Um vértice que aparece apenas como vizinho, sem chave própria, é
tratado como um vértice sem saídas.

Complexidade: O(V + A) de tempo e O(V) de memória, sendo V o número de vértices
e A o número de arestas.
"""

from collections.abc import Collection, Hashable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def componentes_fortemente_conexos(grafo: Mapping[V, Collection[V]]) -> list[list[V]]:
    """Retorna os componentes fortemente conexos do grafo.

    Dentro de cada componente, os vértices saem na ordem em que foram visitados.
    Os componentes saem em ordem topológica inversa: se há uma aresta do
    componente A para o B, então B aparece antes de A.

    >>> componentes_fortemente_conexos({1: [2], 2: [3], 3: [1, 4], 4: []})
    [[4], [1, 2, 3]]
    >>> componentes_fortemente_conexos({"a": ["b"], "b": ["c"]})
    [['c'], ['b'], ['a']]
    >>> componentes_fortemente_conexos({})
    []
    """
    ordem: dict[V, int] = {}
    menor: dict[V, int] = {}
    pilha: list[V] = []
    na_pilha: set[V] = set()
    componentes: list[list[V]] = []

    for origem in grafo:
        if origem in ordem:
            continue
        ordem[origem] = menor[origem] = len(ordem)
        pilha.append(origem)
        na_pilha.add(origem)
        caminho = [(origem, iter(grafo[origem]))]
        while caminho:
            atual, vizinhos = caminho[-1]
            desceu = False
            for vizinho in vizinhos:
                if vizinho not in ordem:
                    ordem[vizinho] = menor[vizinho] = len(ordem)
                    pilha.append(vizinho)
                    na_pilha.add(vizinho)
                    caminho.append((vizinho, iter(grafo.get(vizinho, ()))))
                    desceu = True
                    break
                if vizinho in na_pilha:
                    menor[atual] = min(menor[atual], ordem[vizinho])
            if desceu:
                continue

            caminho.pop()
            if caminho:
                pai = caminho[-1][0]
                menor[pai] = min(menor[pai], menor[atual])
            if menor[atual] == ordem[atual]:
                componente: list[V] = []
                while not componente or componente[-1] != atual:
                    vertice = pilha.pop()
                    na_pilha.remove(vertice)
                    componente.append(vertice)
                componente.reverse()
                componentes.append(componente)
    return componentes
