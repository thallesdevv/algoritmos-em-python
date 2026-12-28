"""Caminho euleriano (algoritmo de Hierholzer).

Um caminho euleriano passa por todas as arestas de um grafo exatamente uma vez.
Se ele termina no vértice em que começou, é um circuito euleriano. O problema
nasceu com as sete pontes de Königsberg e hoje aparece em rotas de coleta de lixo
e de limpeza de ruas, e na montagem de sequências de DNA.

Os graus dos vértices dizem de onde o caminho pode sair:

- sem direção, no máximo dois vértices podem ter grau ímpar. Se houver dois, eles
  são as pontas do caminho; se não houver nenhum, o caminho é um circuito;
- com direção, cada vértice precisa ter tantas saídas quanto entradas. A exceção
  é um par de pontas: o início, com uma saída a mais, e o fim, com uma entrada a
  mais.

Além disso, todas as arestas precisam estar na mesma parte do grafo.

O algoritmo de Hierholzer anda por arestas ainda não usadas até ficar sem saída.
Então recua, anotando cada vértice abandonado, e desvia sempre que encontra um
vértice com arestas sobrando. Lidas de trás para frente, as anotações formam o
caminho, já com os desvios encaixados no lugar certo.

O grafo é uma lista de arestas ``(a, b)``, e não um dicionário de vizinhos, porque
aqui as arestas repetidas importam: duas pontes entre as mesmas margens são duas
travessias. Laços também são aceitos.

Complexidade: O(V + A) de tempo e de memória, sendo V o número de vértices e A o
número de arestas.
"""

from collections.abc import Hashable, Iterable
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _inicios_possiveis(arestas: list[tuple[V, V]], dirigido: bool) -> list[V]:
    """Retorna os vértices de onde um caminho euleriano pode sair, pelos graus.

    A lista vazia indica que os graus tornam o caminho impossível. A conexão do
    grafo não é verificada aqui.

    >>> _inicios_possiveis([(1, 2), (2, 3)], dirigido=False)
    [1, 3]
    >>> _inicios_possiveis([(1, 2), (2, 3)], dirigido=True)
    [1]
    >>> _inicios_possiveis([(1, 2), (1, 3), (1, 4)], dirigido=False)
    []
    """
    saldo: dict[V, int] = {}
    for a, b in arestas:
        saldo[a] = saldo.get(a, 0) + 1
        saldo[b] = saldo.get(b, 0) + (-1 if dirigido else 1)

    if dirigido:
        desiguais = [vertice for vertice, valor in saldo.items() if valor != 0]
        # Os saldos somam zero, então dois desiguais são sempre opostos.
        if len(desiguais) == 2 and abs(saldo[desiguais[0]]) == 1:
            return [vertice for vertice in desiguais if saldo[vertice] == 1]
    else:
        desiguais = [vertice for vertice, valor in saldo.items() if valor % 2 != 0]
        if len(desiguais) == 2:
            return desiguais
    return [] if desiguais else list(saldo)


def caminho_euleriano(
    arestas: Iterable[tuple[V, V]],
    inicio: V | None = None,
    *,
    dirigido: bool = False,
) -> list[V] | None:
    """Retorna os vértices de um caminho que usa cada aresta uma única vez.

    Se ``inicio`` não for informado, o caminho sai do primeiro vértice possível,
    na ordem em que aparecem nas arestas. Retorna ``None`` se não houver caminho
    (ou se nenhum sair de ``inicio``), e uma lista vazia se não houver arestas.
    Lança ``ValueError`` se ``inicio`` não estiver em nenhuma aresta.

    >>> caminho_euleriano([(1, 2), (2, 3), (3, 1), (3, 4)])
    [3, 2, 1, 3, 4]
    >>> caminho_euleriano([("a", "b"), ("c", "a"), ("b", "c")], dirigido=True)
    ['a', 'b', 'c', 'a']
    >>> caminho_euleriano([(1, 2), (3, 4)]) is None
    True
    """
    arestas = list(arestas)
    adjacencia: dict[V, list[tuple[V, int]]] = {}
    for indice, (a, b) in enumerate(arestas):
        adjacencia.setdefault(a, []).append((b, indice))
        vizinhos_de_b = adjacencia.setdefault(b, [])
        if not dirigido:
            vizinhos_de_b.append((a, indice))

    if inicio is not None and inicio not in adjacencia:
        raise ValueError("o vértice inicial não está em nenhuma aresta")
    if not arestas:
        return []

    inicios = _inicios_possiveis(arestas, dirigido)
    if not inicios:
        return None
    if inicio is None:
        inicio = inicios[0]
    elif inicio not in inicios:
        return None

    usadas = [False] * len(arestas)
    # Cada iterador lembra onde parou, então nenhuma aresta é examinada de novo
    # quando a busca volta a um vértice.
    restantes = {vertice: iter(vizinhos) for vertice, vizinhos in adjacencia.items()}
    pilha = [inicio]
    caminho: list[V] = []
    while pilha:
        for vizinho, indice in restantes[pilha[-1]]:
            if not usadas[indice]:
                usadas[indice] = True
                pilha.append(vizinho)
                break
        else:
            caminho.append(pilha.pop())

    # Se sobrou alguma aresta, ela está em outra parte do grafo.
    if len(caminho) != len(arestas) + 1:
        return None
    caminho.reverse()
    return caminho


def circuito_euleriano(
    arestas: Iterable[tuple[V, V]],
    inicio: V | None = None,
    *,
    dirigido: bool = False,
) -> list[V] | None:
    """Retorna um caminho euleriano que volta ao ponto de partida, ou ``None``.

    Os parâmetros são os mesmos de :func:`caminho_euleriano`.

    >>> circuito_euleriano([(1, 2), (2, 3), (3, 1)], inicio=2)
    [2, 1, 3, 2]
    >>> circuito_euleriano([(1, 2), (2, 3)]) is None
    True
    """
    caminho = caminho_euleriano(arestas, inicio, dirigido=dirigido)
    if caminho and caminho[0] != caminho[-1]:
        return None
    return caminho
