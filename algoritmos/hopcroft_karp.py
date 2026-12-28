"""Emparelhamento bipartido máximo (Hopcroft-Karp).

Num grafo bipartido, os vértices se dividem em dois lados e toda aresta liga um
lado ao outro. Um emparelhamento é um conjunto de arestas sem vértices em comum,
e o máximo é o que tem mais arestas: por exemplo, o maior número de pessoas que
podem receber, cada uma, uma tarefa diferente que sabem fazer.

Um caminho aumentante começa e termina em vértices livres e alterna arestas de
fora e de dentro do emparelhamento. Inverter essas arestas aumenta o
emparelhamento em uma unidade, e ele é máximo quando não há mais caminhos assim.
Em vez de procurar um caminho por vez, cada fase do Hopcroft-Karp faz:

1. uma busca em largura, que separa os vértices em níveis e descobre o
   comprimento dos caminhos aumentantes mais curtos;
2. buscas em profundidade, que seguem esses níveis e aproveitam vários caminhos
   curtos sem vértices em comum.

O comprimento mínimo cresce a cada fase, o que limita o número de fases a
O(√V).

Complexidade: O(E · √V) de tempo, O(V + E) de memória.
"""

from collections.abc import Hashable, Iterable, Iterator, Mapping


def _calcular_niveis(
    vizinhos: dict[Hashable, list[Hashable]],
    par_esquerda: dict[Hashable, Hashable],
    par_direita: dict[Hashable, Hashable],
) -> tuple[dict[Hashable, int], bool]:
    """Busca em largura a partir dos vértices livres da esquerda.

    Retorna o nível de cada vértice da esquerda alcançado e se existe algum
    caminho aumentante. A busca para no nível em que surge o primeiro caminho.

    >>> _calcular_niveis({"a": [1], "b": [1]}, {"a": 1}, {1: "a"})
    ({'b': 0, 'a': 1}, False)
    >>> _calcular_niveis({"a": [1]}, {}, {})
    ({'a': 0}, True)
    """
    camada = [vertice for vertice in vizinhos if vertice not in par_esquerda]
    niveis = {vertice: 0 for vertice in camada}
    encontrou = False
    nivel = 0
    while camada and not encontrou:
        nivel += 1
        proxima: list[Hashable] = []
        for vertice in camada:
            for vizinho in vizinhos[vertice]:
                if vizinho not in par_direita:
                    encontrou = True
                    continue
                seguinte = par_direita[vizinho]
                if seguinte not in niveis:
                    niveis[seguinte] = nivel
                    proxima.append(seguinte)
        camada = proxima
    return niveis, encontrou


def _aumentar(
    raiz: Hashable,
    pendentes: dict[Hashable, Iterator[Hashable]],
    niveis: dict[Hashable, int],
    par_esquerda: dict[Hashable, Hashable],
    par_direita: dict[Hashable, Hashable],
) -> bool:
    """Procura um caminho aumentante a partir de ``raiz`` e o aplica, se existir.

    A busca em profundidade usa uma pilha explícita, para não esbarrar no limite
    de recursão. Os iteradores em ``pendentes`` são compartilhados pela fase
    inteira, então cada aresta é examinada no máximo uma vez por fase.

    >>> esquerda, direita = {"a": 1}, {1: "a"}
    >>> pendentes = {"a": iter([1, 2]), "b": iter([1])}
    >>> _aumentar("b", pendentes, {"b": 0, "a": 1}, esquerda, direita)
    True
    >>> esquerda == {"a": 2, "b": 1}
    True
    """
    caminho = [raiz]
    escolhidos: list[Hashable] = []
    while caminho:
        atual = caminho[-1]
        for vizinho in pendentes[atual]:
            if vizinho not in par_direita:
                escolhidos.append(vizinho)
                for esquerdo, direito in zip(caminho, escolhidos):
                    par_esquerda[esquerdo] = direito
                    par_direita[direito] = esquerdo
                return True
            seguinte = par_direita[vizinho]
            if niveis.get(seguinte) == niveis[atual] + 1:
                escolhidos.append(vizinho)
                caminho.append(seguinte)
                break
        else:
            # Sem saída: volta um passo e tenta outra aresta do vértice anterior.
            caminho.pop()
            if escolhidos:
                escolhidos.pop()
    return False


def hopcroft_karp(
    grafo: Mapping[Hashable, Iterable[Hashable]],
) -> dict[Hashable, Hashable]:
    """Retorna um emparelhamento máximo do grafo bipartido ``grafo``.

    As chaves de ``grafo`` são os vértices da esquerda, e os valores são os
    vizinhos de cada um, na direita. O resultado associa cada vértice emparelhado
    da esquerda ao seu par; quem ficou sem par não aparece. Pode haver mais de um
    emparelhamento máximo, e a função retorna um deles.

    Lança ``ValueError`` se um mesmo vértice aparecer dos dois lados.

    >>> pares = hopcroft_karp({"ana": ["x", "y"], "bia": ["x"], "caio": ["y", "z"]})
    >>> pares == {"ana": "y", "bia": "x", "caio": "z"}
    True
    >>> len(hopcroft_karp({"ana": ["x"], "bia": ["x"]}))
    1
    >>> hopcroft_karp({})
    {}
    """
    vizinhos = {vertice: list(lista) for vertice, lista in grafo.items()}
    for lista in vizinhos.values():
        for vizinho in lista:
            if vizinho in vizinhos:
                raise ValueError(f"o vértice {vizinho!r} aparece dos dois lados")

    par_esquerda: dict[Hashable, Hashable] = {}
    par_direita: dict[Hashable, Hashable] = {}
    while True:
        niveis, encontrou = _calcular_niveis(vizinhos, par_esquerda, par_direita)
        if not encontrou:
            return par_esquerda
        pendentes = {vertice: iter(lista) for vertice, lista in vizinhos.items()}
        for vertice in vizinhos:
            if vertice not in par_esquerda:
                _aumentar(vertice, pendentes, niveis, par_esquerda, par_direita)
