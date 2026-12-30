"""Coloração de grafo.

Pinta os vértices de um grafo de modo que vizinhos nunca tenham a mesma cor. O
menor número de cores que basta é o número cromático do grafo. O problema
aparece ao montar grades de horário (aulas em conflito são vizinhas e as cores
são os horários), distribuir frequências de rádio e alocar registradores em
compiladores.

A solução usa backtracking: pinta um vértice por vez e, quando algum fica sem
cor possível, desfaz a última escolha e tenta a próxima. Duas ideias reduzem a
busca:

- O próximo vértice é sempre o mais restrito, ou seja, o que já tem mais cores
  diferentes entre os vizinhos (critério DSATUR). Nos empates, vence o que tem
  mais vizinhos.
- Trocar os nomes das cores não muda a solução. Por isso, um vértice só pode
  receber uma cor já usada ou a primeira ainda não usada.

O grafo é um dicionário em que cada vértice aponta para a coleção de seus
vizinhos. Como as arestas não têm direção, basta declarar cada uma em um dos
dois vértices.

Complexidade, para V vértices, A arestas e k cores: O(k^V) escolhas no pior
caso, cada uma com custo O(V + A), e O(V * k + A) de memória. O problema é
NP-difícil, mas as podas resolvem rápido muitos grafos pequenos.
"""

from collections.abc import Collection, Hashable, Iterator, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _montar_adjacencia(grafo: Mapping[V, Collection[V]]) -> dict[V, set[V]]:
    """Retorna os vizinhos de cada vértice, com as arestas nos dois sentidos.

    >>> _montar_adjacencia({1: [2], 3: []})
    {1: {2}, 3: set(), 2: {1}}
    >>> _montar_adjacencia({1: [1]})
    Traceback (most recent call last):
        ...
    ValueError: um vértice ligado a si mesmo não pode ser colorido: 1
    """
    adjacencia: dict[V, set[V]] = {vertice: set() for vertice in grafo}
    for vertice, vizinhos in grafo.items():
        for vizinho in vizinhos:
            if vizinho == vertice:
                raise ValueError(
                    f"um vértice ligado a si mesmo não pode ser colorido: {vertice!r}"
                )
            adjacencia[vertice].add(vizinho)
            adjacencia.setdefault(vizinho, set()).add(vertice)
    return adjacencia


def colorir_grafo(
    grafo: Mapping[V, Collection[V]], quantidade_de_cores: int
) -> dict[V, int] | None:
    """Pinta o grafo com no máximo ``quantidade_de_cores`` cores.

    Retorna a cor de cada vértice, numerada a partir de 0, ou ``None`` se as
    cores não bastarem.

    >>> colorir_grafo({"a": ["b"], "b": ["c"], "c": []}, 2)
    {'a': 1, 'b': 0, 'c': 1}
    >>> colorir_grafo({1: [2, 3], 2: [3]}, 2) is None
    True
    """
    if quantidade_de_cores < 0:
        raise ValueError("a quantidade de cores não pode ser negativa")
    adjacencia = _montar_adjacencia(grafo)
    cores: dict[V, int] = {}

    def cores_dos_vizinhos(vertice: V) -> set[int]:
        return {cores[vizinho] for vizinho in adjacencia[vertice] if vizinho in cores}

    def abrir_proximo(usadas: int) -> tuple[V, Iterator[int], int]:
        """Escolhe o vértice mais restrito e lista as cores que ele aceita."""
        vertice = max(
            (v for v in adjacencia if v not in cores),
            key=lambda v: (len(cores_dos_vizinhos(v)), len(adjacencia[v])),
        )
        proibidas = cores_dos_vizinhos(vertice)
        limite = min(usadas + 1, quantidade_de_cores)
        opcoes = [cor for cor in range(limite) if cor not in proibidas]
        return vertice, iter(opcoes), usadas

    if not adjacencia:
        return {}
    # Pilha explícita em vez de recursão, para suportar grafos grandes. Cada
    # item guarda também quantas cores estavam em uso antes daquele vértice.
    pilha = [abrir_proximo(0)]
    while pilha:
        vertice, opcoes, usadas = pilha[-1]
        cor = next(opcoes, None)
        if cor is None:
            pilha.pop()
            if pilha:
                del cores[pilha[-1][0]]
            continue
        cores[vertice] = cor
        if len(cores) == len(adjacencia):
            return {v: cores[v] for v in adjacencia}
        pilha.append(abrir_proximo(max(usadas, cor + 1)))
    return None


def coloracao_minima(grafo: Mapping[V, Collection[V]]) -> dict[V, int]:
    """Pinta o grafo com o menor número possível de cores.

    >>> coloracao_minima({1: [2, 3], 2: [3]})
    {1: 0, 2: 1, 3: 2}
    >>> coloracao_minima({})
    {}
    """
    quantidade = 0
    while (cores := colorir_grafo(grafo, quantidade)) is None:
        quantidade += 1
    return cores


def numero_cromatico(grafo: Mapping[V, Collection[V]]) -> int:
    """Retorna o menor número de cores que basta para pintar o grafo.

    >>> numero_cromatico({1: [2], 2: [3], 3: [4], 4: [1]})
    2
    >>> numero_cromatico({1: [2], 2: [3], 3: [4], 4: [5], 5: [1]})
    3
    """
    return len(set(coloracao_minima(grafo).values()))
