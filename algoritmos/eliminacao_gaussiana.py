"""Eliminação gaussiana.

Resolve um sistema linear A·x = b com n equações e n incógnitas em duas fases:

1. Eliminação: subtrai múltiplos de uma linha das linhas abaixo dela, até que
   a matriz fique triangular superior.
2. Substituição regressiva: a última equação tem uma só incógnita; resolvida
   ela, sobe-se linha a linha trocando as incógnitas já conhecidas.

Em cada coluna escolhe-se como pivô a linha com o maior coeficiente em relação
ao tamanho da própria linha (pivoteamento parcial com escala). Isso evita
divisões por zero e reduz os erros de arredondamento. Se nem o melhor pivô se
distingue de zero, a matriz é singular: o sistema não tem solução única.

Complexidade: O(n³) de tempo, O(n²) de memória (cópia da matriz).
"""

from collections.abc import Sequence
from math import isfinite

TOLERANCIA = 1e-12


def _validar(
    matriz: Sequence[Sequence[float]], termos: Sequence[float]
) -> None:
    """Levanta ``ValueError`` se as dimensões ou os valores forem inválidos."""
    n = len(matriz)
    if n == 0:
        raise ValueError("o sistema não pode ser vazio")
    if any(len(linha) != n for linha in matriz):
        raise ValueError("a matriz deve ser quadrada")
    if len(termos) != n:
        raise ValueError("deve haver um termo independente por equação")
    if not all(isfinite(valor) for linha in (*matriz, termos) for valor in linha):
        raise ValueError("todos os valores devem ser finitos")


def eliminacao_gaussiana(
    matriz: Sequence[Sequence[float]], termos: Sequence[float]
) -> list[float]:
    """Retorna o vetor x que satisfaz ``matriz``·x = ``termos``.

    As entradas não são modificadas. Levanta ``ValueError`` se o sistema for
    vazio, tiver dimensões incompatíveis ou não tiver solução única.

    >>> eliminacao_gaussiana([[2, 0], [0, 4]], [6, 8])
    [3.0, 2.0]
    >>> eliminacao_gaussiana([[0, 1], [1, 0]], [5, 7])
    [7.0, 5.0]
    >>> eliminacao_gaussiana([[1, 2], [2, 4]], [3, 6])
    Traceback (most recent call last):
        ...
    ValueError: a matriz é singular: não há solução única
    """
    _validar(matriz, termos)
    n = len(matriz)
    # Matriz aumentada: cada linha guarda os coeficientes e o termo independente.
    aumentada = [
        [float(valor) for valor in linha] + [float(termo)]
        for linha, termo in zip(matriz, termos)
    ]
    escalas = [max(abs(valor) for valor in linha[:n]) for linha in aumentada]
    if 0 in escalas:
        raise ValueError("a matriz é singular: não há solução única")

    for coluna in range(n):
        pivo = max(
            range(coluna, n), key=lambda i: abs(aumentada[i][coluna]) / escalas[i]
        )
        if abs(aumentada[pivo][coluna]) / escalas[pivo] < TOLERANCIA:
            raise ValueError("a matriz é singular: não há solução única")
        aumentada[coluna], aumentada[pivo] = aumentada[pivo], aumentada[coluna]
        escalas[coluna], escalas[pivo] = escalas[pivo], escalas[coluna]

        for linha in range(coluna + 1, n):
            fator = aumentada[linha][coluna] / aumentada[coluna][coluna]
            aumentada[linha][coluna] = 0.0
            for j in range(coluna + 1, n + 1):
                aumentada[linha][j] -= fator * aumentada[coluna][j]

    solucao = [0.0] * n
    for linha in range(n - 1, -1, -1):
        conhecidos = sum(
            aumentada[linha][j] * solucao[j] for j in range(linha + 1, n)
        )
        solucao[linha] = (aumentada[linha][n] - conhecidos) / aumentada[linha][linha]
    return solucao
