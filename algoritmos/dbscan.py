"""Agrupamento por densidade (DBSCAN).

Agrupa pontos que estão em regiões densas e separa os isolados como ruído. Ao
contrário do k-means, não é preciso dizer quantos grupos existem, e eles podem
ter qualquer formato. Cada ponto se encaixa em um de três papéis:

- núcleo: tem ao menos ``min_pontos`` vizinhos a até ``raio`` de distância,
  contando ele mesmo;
- borda: não é núcleo, mas está na vizinhança de um;
- ruído: não é núcleo nem está perto de um.

Cada grupo nasce em um núcleo ainda sem grupo e se expande pelos vizinhos. Só os
núcleos continuam a expansão; as bordas entram no grupo, mas param ali. Uma
borda ao alcance de dois grupos fica com o que foi descoberto primeiro, então
esse caso depende da ordem dos pontos.

Complexidade, com n pontos de dimensão d: O(n² * d) de tempo, pois cada
vizinhança é achada comparando com todos os pontos, e O(n) de memória.
"""

import math
from collections import deque
from collections.abc import Sequence

Ponto = Sequence[float]

RUIDO = -1


def vizinhos(pontos: Sequence[Ponto], indice: int, raio: float) -> list[int]:
    """Retorna os índices dos pontos a até ``raio`` do ponto em ``indice``.

    O próprio ponto faz parte da vizinhança.

    >>> vizinhos([(0, 0), (1, 0), (5, 0)], 0, 1)
    [0, 1]
    >>> vizinhos([(0, 0), (1, 0), (5, 0)], 2, 1)
    [2]
    """
    centro = pontos[indice]
    return [i for i, ponto in enumerate(pontos) if math.dist(centro, ponto) <= raio]


def dbscan(pontos: Sequence[Ponto], raio: float, min_pontos: int) -> list[int]:
    """Retorna o grupo de cada ponto: 0, 1, 2... ou ``RUIDO`` (-1).

    >>> dbscan([(0, 0), (0, 1), (1, 0), (8, 8), (8, 9), (9, 8), (4, 20)], 1.5, 3)
    [0, 0, 0, 1, 1, 1, -1]
    >>> dbscan([(0,), (10,), (20,)], raio=1, min_pontos=2)
    [-1, -1, -1]
    >>> dbscan([(0,)], raio=0, min_pontos=2)
    Traceback (most recent call last):
        ...
    ValueError: o raio deve ser um número positivo
    """
    if not (math.isfinite(raio) and raio > 0):
        raise ValueError("o raio deve ser um número positivo")
    if min_pontos < 1:
        raise ValueError("o mínimo de pontos deve ser ao menos 1")
    if any(len(ponto) != len(pontos[0]) for ponto in pontos):
        raise ValueError("todos os pontos devem ter a mesma dimensão")
    if not all(math.isfinite(valor) for ponto in pontos for valor in ponto):
        raise ValueError("as coordenadas devem ser números finitos")

    # Todos começam como ruído; quem for alcançado por um núcleo muda de grupo.
    grupos = [RUIDO] * len(pontos)
    visitados = [False] * len(pontos)
    proximo_grupo = 0
    for inicio in range(len(pontos)):
        if visitados[inicio]:
            continue
        visitados[inicio] = True
        fila = deque([inicio])
        while fila:
            vizinhanca = vizinhos(pontos, fila.popleft(), raio)
            if len(vizinhanca) < min_pontos:
                continue
            for indice in vizinhanca:
                if grupos[indice] == RUIDO:
                    grupos[indice] = proximo_grupo
                if not visitados[indice]:
                    visitados[indice] = True
                    fila.append(indice)
        # O início só ganha grupo se for núcleo, e aí o grupo está completo.
        if grupos[inicio] != RUIDO:
            proximo_grupo += 1
    return grupos
