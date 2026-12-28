"""Pontes e pontos de articulação.

Num grafo não dirigido, uma ponte é uma aresta cuja remoção separa vértices que
antes estavam ligados. Um ponto de articulação é um vértice com o mesmo efeito.
Os dois mostram os pontos únicos de falha de uma rede: o cabo ou o roteador que,
se cair, deixa parte dela isolada.

Uma única busca em profundidade encontra ambos. Cada vértice recebe um número
pela ordem de visita e guarda o menor número que a sua subárvore alcança usando
no máximo uma aresta de retorno. Para um vértice ``pai`` e um ``filho`` na
árvore da busca:

- se o filho não alcança o pai nem ninguém antes dele por outro caminho, a
  aresta entre os dois é uma ponte;
- se o filho não alcança ninguém antes do pai, o pai é um ponto de articulação.
  A raiz da busca é a exceção: ela só é articulação se tiver mais de um filho.

A busca usa uma pilha explícita em vez de recursão, para não esbarrar no limite
de recursão do Python em grafos profundos.

O grafo é um dicionário em que cada vértice aponta para a coleção de seus
vizinhos. Como as arestas não têm direção, basta declarar cada uma em um dos
dois vértices. Arestas repetidas contam como uma só e laços são ignorados.

Complexidade: O(V + A) de tempo e de memória, sendo V o número de vértices e A o
número de arestas.
"""

from collections.abc import Collection, Hashable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _tornar_simetrico(grafo: Mapping[V, Collection[V]]) -> dict[V, dict[V, None]]:
    """Retorna o grafo com cada aresta nos dois vértices, sem repetições nem laços.

    Os vizinhos ficam em dicionários, e não em conjuntos, para manter a ordem.

    >>> _tornar_simetrico({1: [2, 2, 1]})
    {1: {2: None}, 2: {1: None}}
    >>> _tornar_simetrico({1: []})
    {1: {}}
    """
    simetrico: dict[V, dict[V, None]] = {vertice: {} for vertice in grafo}
    for vertice, vizinhos in grafo.items():
        for vizinho in vizinhos:
            if vizinho != vertice:
                simetrico[vertice][vizinho] = None
                simetrico.setdefault(vizinho, {})[vertice] = None
    return simetrico


def pontes_e_articulacoes(
    grafo: Mapping[V, Collection[V]],
) -> tuple[list[tuple[V, V]], list[V]]:
    """Retorna as pontes e os pontos de articulação do grafo.

    Cada ponte sai como ``(a, b)``, sendo ``a`` o vértice visitado primeiro. As
    duas listas seguem a ordem de visita da busca em profundidade.

    >>> pontes_e_articulacoes({1: [2], 2: [3], 3: [1, 4], 4: [5]})
    ([(3, 4), (4, 5)], [3, 4])
    >>> pontes_e_articulacoes({"a": ["b"], "b": ["c"], "c": ["a"]})
    ([], [])
    >>> pontes_e_articulacoes({"a": ["b"]})
    ([('a', 'b')], [])
    """
    adjacencia = _tornar_simetrico(grafo)
    ordem: dict[V, int] = {}
    menor: dict[V, int] = {}
    pai: dict[V, V] = {}
    raizes: set[V] = set()

    for raiz in adjacencia:
        if raiz in ordem:
            continue
        raizes.add(raiz)
        ordem[raiz] = menor[raiz] = len(ordem)
        caminho = [(raiz, iter(adjacencia[raiz]))]
        while caminho:
            atual, vizinhos = caminho[-1]
            for vizinho in vizinhos:
                if vizinho not in ordem:
                    pai[vizinho] = atual
                    ordem[vizinho] = menor[vizinho] = len(ordem)
                    caminho.append((vizinho, iter(adjacencia[vizinho])))
                    break
                if atual in raizes or vizinho != pai[atual]:
                    menor[atual] = min(menor[atual], ordem[vizinho])
            else:
                caminho.pop()
                if caminho:
                    anterior = caminho[-1][0]
                    menor[anterior] = min(menor[anterior], menor[atual])

    pontes: list[tuple[V, V]] = []
    articulacoes: set[V] = set()
    filhos_da_raiz = dict.fromkeys(raizes, 0)
    for filho, anterior in pai.items():
        if menor[filho] > ordem[anterior]:
            pontes.append((anterior, filho))
        if anterior in raizes:
            filhos_da_raiz[anterior] += 1
            if filhos_da_raiz[anterior] > 1:
                articulacoes.add(anterior)
        elif menor[filho] >= ordem[anterior]:
            articulacoes.add(anterior)
    return pontes, [vertice for vertice in ordem if vertice in articulacoes]
