"""Decomposição LU.

Fatora uma matriz quadrada A no produto de duas matrizes triangulares:

- L (*lower*), triangular inferior com 1 na diagonal, guarda os fatores usados
  na eliminação gaussiana;
- U (*upper*), triangular superior, é o resultado dessa eliminação.

Em cada coluna escolhe-se como pivô o maior valor em módulo (pivoteamento
parcial), o que pode trocar linhas de lugar. Por isso a fatoração obtida é
P·A = L·U, em que P é a permutação das linhas. Ela existe para toda matriz
quadrada, inclusive as singulares.

A vantagem sobre a eliminação gaussiana direta é o reaproveitamento: fatorada a
matriz uma vez, cada novo vetor b de A·x = b exige apenas duas substituições,
L·y = P·b e depois U·x = y.

Complexidade: O(n³) de tempo para fatorar, O(n²) para resolver cada sistema e
O(n) para o determinante; O(n²) de memória.
"""

from collections.abc import Sequence
from math import isfinite
from typing import NamedTuple

TOLERANCIA = 1e-12


class FatoracaoLU(NamedTuple):
    """Fatores de P·A = L·U.

    ``permutacao[i]`` é o índice, na matriz original, da linha que ficou na
    posição ``i``. ``sinal`` é 1 se o número de trocas foi par e -1 se ímpar.
    """

    inferior: list[list[float]]
    superior: list[list[float]]
    permutacao: list[int]
    sinal: int


def decomposicao_lu(matriz: Sequence[Sequence[float]]) -> FatoracaoLU:
    """Retorna a fatoração P·A = L·U de ``matriz``, sem modificá-la.

    Levanta ``ValueError`` se a matriz for vazia, não for quadrada ou tiver
    valores não finitos.

    >>> fatoracao = decomposicao_lu([[2, 1], [4, 6]])
    >>> fatoracao.inferior
    [[1.0, 0.0], [0.5, 1.0]]
    >>> fatoracao.superior
    [[4.0, 6.0], [0.0, -2.0]]
    >>> fatoracao.permutacao
    [1, 0]
    """
    n = len(matriz)
    if n == 0:
        raise ValueError("a matriz não pode ser vazia")
    if any(len(linha) != n for linha in matriz):
        raise ValueError("a matriz deve ser quadrada")
    if not all(isfinite(valor) for linha in matriz for valor in linha):
        raise ValueError("todos os valores devem ser finitos")

    superior = [[float(valor) for valor in linha] for linha in matriz]
    inferior = [[0.0] * n for _ in range(n)]
    permutacao = list(range(n))
    sinal = 1

    for coluna in range(n):
        pivo = max(range(coluna, n), key=lambda i: abs(superior[i][coluna]))
        if pivo != coluna:
            for linhas in (superior, inferior, permutacao):
                linhas[coluna], linhas[pivo] = linhas[pivo], linhas[coluna]
            sinal = -sinal
        inferior[coluna][coluna] = 1.0
        if superior[coluna][coluna] == 0:
            continue  # A coluna já está zerada: não há o que eliminar.

        for linha in range(coluna + 1, n):
            fator = superior[linha][coluna] / superior[coluna][coluna]
            inferior[linha][coluna] = fator
            superior[linha][coluna] = 0.0
            for j in range(coluna + 1, n):
                superior[linha][j] -= fator * superior[coluna][j]

    return FatoracaoLU(inferior, superior, permutacao, sinal)


def _e_singular(fatoracao: FatoracaoLU) -> bool:
    """Indica se algum pivô é zero ou não passa de erro de arredondamento.

    Cada pivô é comparado com a soma dos módulos das parcelas que o formaram,
    de modo que o resultado não depende da escala das linhas ou colunas.
    """
    inferior, superior = fatoracao.inferior, fatoracao.superior
    for i in range(len(superior)):
        grandeza = sum(
            abs(inferior[i][k] * superior[k][i]) for k in range(i + 1)
        )
        if abs(superior[i][i]) <= TOLERANCIA * grandeza:
            return True
    return False


def resolver_com_lu(
    fatoracao: FatoracaoLU, termos: Sequence[float]
) -> list[float]:
    """Retorna o vetor x que satisfaz A·x = ``termos``, dada a fatoração de A.

    Levanta ``ValueError`` se o número de termos for incompatível, se algum
    deles não for finito ou se A for singular.

    >>> fatoracao = decomposicao_lu([[2, 1], [4, 6]])
    >>> resolver_com_lu(fatoracao, [4, 16])
    [1.0, 2.0]
    >>> resolver_com_lu(fatoracao, [3, 10])
    [1.0, 1.0]
    """
    inferior, superior, permutacao, _ = fatoracao
    n = len(superior)
    if len(termos) != n:
        raise ValueError("deve haver um termo independente por equação")
    if not all(isfinite(termo) for termo in termos):
        raise ValueError("todos os valores devem ser finitos")
    if _e_singular(fatoracao):
        raise ValueError("a matriz é singular: não há solução única")

    # Substituição progressiva: L·y = P·b.
    intermediario = [0.0] * n
    for i in range(n):
        conhecidos = sum(inferior[i][j] * intermediario[j] for j in range(i))
        intermediario[i] = termos[permutacao[i]] - conhecidos

    # Substituição regressiva: U·x = y.
    solucao = [0.0] * n
    for i in range(n - 1, -1, -1):
        conhecidos = sum(superior[i][j] * solucao[j] for j in range(i + 1, n))
        solucao[i] = (intermediario[i] - conhecidos) / superior[i][i]
    return solucao


def determinante_com_lu(fatoracao: FatoracaoLU) -> float:
    """Retorna o determinante de A: o produto dos pivôs com o sinal das trocas.

    >>> determinante_com_lu(decomposicao_lu([[2, 1], [4, 6]]))
    8.0
    >>> determinante_com_lu(decomposicao_lu([[3, 0], [0, 5]]))
    15.0
    """
    determinante = float(fatoracao.sinal)
    for i, linha in enumerate(fatoracao.superior):
        determinante *= linha[i]
    return determinante
