"""Busca A*.

Encontra o caminho de menor custo entre dois vértices de um grafo com pesos não
negativos. Funciona como o algoritmo de Dijkstra, mas a fila de prioridade é
ordenada por ``g + h``: ``g`` é o custo já percorrido desde a origem e ``h`` é
uma estimativa (heurística) do custo que falta até o destino. A estimativa guia
a busca na direção do destino e evita explorar vértices pouco promissores.

O caminho é ótimo se a heurística for admissível, isto é, se nunca superestimar
o custo restante. Uma heurística que sempre vale zero equivale a Dijkstra.

O grafo é um dicionário em que cada vértice aponta para outro dicionário, no
formato ``{vizinho: peso}``. Um vértice que aparece apenas como vizinho, sem
chave própria, é tratado como um vértice sem saídas.

Complexidade: O((V + A) log V) de tempo e O(V + A) de memória se a heurística for
consistente (``h(u) <= peso(u, v) + h(v)`` em toda aresta), sendo V o número de
vértices e A o número de arestas. Se ela for admissível mas não consistente, o
resultado continua ótimo, porém um vértice pode ser expandido várias vezes e o
tempo, no pior caso, é exponencial.
"""

from collections.abc import Callable, Hashable, Mapping, Sequence
from heapq import heappop, heappush
from typing import TypeVar

V = TypeVar("V", bound=Hashable)
Posicao = tuple[int, int]


def _validar_grafo(grafo: Mapping[V, Mapping[V, float]]) -> None:
    """Lança ``ValueError`` se alguma aresta tiver peso negativo ou NaN."""
    for vertice, vizinhos in grafo.items():
        for vizinho, peso in vizinhos.items():
            if not peso >= 0:
                raise ValueError(
                    f"peso inválido na aresta {vertice!r} -> {vizinho!r}: {peso!r}"
                )


def _validar_vertice(grafo: Mapping[V, Mapping[V, float]], vertice: V) -> None:
    """Lança ``ValueError`` se ``vertice`` não aparecer no grafo."""
    if vertice in grafo:
        return
    if any(vertice in vizinhos for vizinhos in grafo.values()):
        return
    raise ValueError(f"vértice inexistente no grafo: {vertice!r}")


def a_estrela(
    grafo: Mapping[V, Mapping[V, float]],
    origem: V,
    destino: V,
    heuristica: Callable[[V], float],
) -> tuple[float, list[V]] | None:
    """Retorna o custo e os vértices do caminho mais barato, ou None se não houver.

    ``heuristica`` recebe um vértice e estima o custo dele até ``destino``. Lança
    ``ValueError`` se ``origem`` ou ``destino`` não existir no grafo, ou se houver
    peso ou estimativa negativa.

    >>> grafo = {"a": {"b": 4, "c": 1}, "b": {}, "c": {"b": 2}}
    >>> a_estrela(grafo, "a", "b", {"a": 3, "b": 0, "c": 2}.get)
    (3, ['a', 'c', 'b'])
    >>> a_estrela(grafo, "b", "a", lambda vertice: 0) is None
    True
    """
    _validar_grafo(grafo)
    _validar_vertice(grafo, origem)
    _validar_vertice(grafo, destino)

    estimativas: dict[V, float] = {}

    def estimar(vertice: V) -> float:
        if vertice not in estimativas:
            valor = heuristica(vertice)
            if not valor >= 0:
                raise ValueError(f"estimativa inválida para {vertice!r}: {valor!r}")
            estimativas[vertice] = valor
        return estimativas[vertice]

    custos: dict[V, float] = {origem: 0}
    anterior: dict[V, V] = {}
    # O contador desempata prioridades iguais sem precisar comparar os vértices.
    contador = 0
    fila = [(estimar(origem), contador, 0, origem)]
    while fila:
        _, _, custo, atual = heappop(fila)
        if atual == destino:
            caminho = [destino]
            while caminho[-1] in anterior:
                caminho.append(anterior[caminho[-1]])
            caminho.reverse()
            return custos[destino], caminho
        if custo > custos[atual]:
            # Entrada antiga: já se achou um caminho mais barato até este vértice.
            continue
        for vizinho, peso in grafo.get(atual, {}).items():
            novo_custo = custo + peso
            if vizinho not in custos or novo_custo < custos[vizinho]:
                custos[vizinho] = novo_custo
                anterior[vizinho] = atual
                contador += 1
                prioridade = novo_custo + estimar(vizinho)
                heappush(fila, (prioridade, contador, novo_custo, vizinho))
    return None


def menor_caminho_na_grade(
    grade: Sequence[str], inicio: Posicao, fim: Posicao
) -> list[Posicao] | None:
    """Retorna as posições do menor caminho numa grade, ou None se não houver.

    Cada posição é um par ``(linha, coluna)``, ``#`` é parede e qualquer outro
    caractere é livre. Os movimentos são para cima, baixo, esquerda e direita, por
    isso a heurística usada é a distância de Manhattan. Lança ``ValueError`` se
    ``inicio`` ou ``fim`` estiver fora da grade ou numa parede.

    >>> menor_caminho_na_grade([".#.", "..."], (0, 0), (0, 2))
    [(0, 0), (1, 0), (1, 1), (1, 2), (0, 2)]
    >>> menor_caminho_na_grade([".#."], (0, 0), (0, 2)) is None
    True
    """
    livres = {
        (i, j)
        for i, linha in enumerate(grade)
        for j, celula in enumerate(linha)
        if celula != "#"
    }
    for posicao in (inicio, fim):
        if posicao not in livres:
            raise ValueError(f"posição fora da grade ou numa parede: {posicao!r}")
    grafo = {
        (i, j): {
            vizinha: 1
            for vizinha in ((i - 1, j), (i, j + 1), (i + 1, j), (i, j - 1))
            if vizinha in livres
        }
        for i, j in livres
    }

    def distancia_de_manhattan(posicao: Posicao) -> int:
        return abs(posicao[0] - fim[0]) + abs(posicao[1] - fim[1])

    resultado = a_estrela(grafo, inicio, fim, distancia_de_manhattan)
    return None if resultado is None else resultado[1]
