"""K vizinhos mais próximos (KNN).

Classifica um ponto olhando para os ``k`` exemplos conhecidos mais perto dele:
o rótulo mais votado entre esses vizinhos vence. Não há etapa de treino; todo
o trabalho acontece na hora da consulta, comparando o ponto com cada exemplo.

Um heap de tamanho ``k`` guarda os melhores candidatos vistos até o momento,
o que evita ordenar todos os exemplos.

Complexidade, para n exemplos com d dimensões: O(n * (d + log k)) de tempo e
O(k) de memória por consulta.
"""

import heapq
from collections.abc import Hashable, Sequence

Ponto = Sequence[float]


def distancia_ao_quadrado(a: Ponto, b: Ponto) -> float:
    """Retorna o quadrado da distância euclidiana entre ``a`` e ``b``.

    A raiz quadrada é dispensável aqui, pois não muda a ordem das distâncias.

    >>> distancia_ao_quadrado((0, 0), (3, 4))
    25
    >>> distancia_ao_quadrado((1, 1, 1), (1, 1, 1))
    0
    """
    if len(a) != len(b):
        raise ValueError("os pontos devem ter a mesma dimensão")
    return sum((x - y) * (x - y) for x, y in zip(a, b))


def vizinhos_mais_proximos(pontos: Sequence[Ponto], alvo: Ponto, k: int) -> list[int]:
    """Retorna os índices dos ``k`` pontos mais próximos, do mais perto ao mais longe.

    Em caso de distâncias iguais, o ponto de menor índice vem primeiro.

    >>> vizinhos_mais_proximos([(0, 0), (5, 5), (1, 0)], (0, 0), 2)
    [0, 2]
    >>> vizinhos_mais_proximos([(1,), (-1,), (9,)], (0,), 1)
    [0]
    """
    if not 1 <= k <= len(pontos):
        raise ValueError("k deve estar entre 1 e a quantidade de pontos")

    # heapq mantém o menor item no topo. Com os sinais trocados, o topo passa a
    # ser o pior candidato, justamente o que deve sair quando surge um melhor.
    candidatos: list[tuple[float, int]] = []
    for indice, ponto in enumerate(pontos):
        candidato = (-distancia_ao_quadrado(ponto, alvo), -indice)
        if len(candidatos) < k:
            heapq.heappush(candidatos, candidato)
        elif candidato > candidatos[0]:
            heapq.heapreplace(candidatos, candidato)

    do_pior_ao_melhor = [-heapq.heappop(candidatos)[1] for _ in range(k)]
    return do_pior_ao_melhor[::-1]


def classificar_knn(
    pontos: Sequence[Ponto], rotulos: Sequence[Hashable], alvo: Ponto, k: int = 3
) -> Hashable:
    """Retorna o rótulo mais comum entre os ``k`` vizinhos mais próximos de ``alvo``.

    Se houver empate na votação, vence o rótulo que tem o vizinho mais próximo.

    >>> pontos = [(1, 1), (1, 2), (2, 1), (8, 8), (8, 9), (9, 8)]
    >>> rotulos = ["azul", "azul", "azul", "verde", "verde", "verde"]
    >>> classificar_knn(pontos, rotulos, (2, 2))
    'azul'
    >>> classificar_knn(pontos, rotulos, (7, 9))
    'verde'
    """
    if len(pontos) != len(rotulos):
        raise ValueError("deve haver exatamente um rótulo para cada ponto")

    votos: dict[Hashable, int] = {}
    for indice in vizinhos_mais_proximos(pontos, alvo, k):
        rotulo = rotulos[indice]
        votos[rotulo] = votos.get(rotulo, 0) + 1

    # O dicionário preserva a ordem de inserção (do vizinho mais perto ao mais
    # longe) e max() devolve o primeiro máximo, o que resolve os empates.
    return max(votos, key=lambda rotulo: votos[rotulo])
