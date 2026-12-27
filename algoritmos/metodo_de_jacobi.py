"""Método iterativo de Jacobi.

Resolve um sistema linear A·x = b por aproximações sucessivas. Isolando a
incógnita i na equação i, obtém-se

    x_i = (b_i - soma de a_ij · x_j para j != i) / a_ii

Partindo de um palpite, calcula-se o lado direito de todas as equações com os
valores da iteração anterior e repete-se até que x quase não mude. Como cada
incógnita depende só da iteração anterior, todas podem ser calculadas em
paralelo.

A convergência é garantida, para qualquer palpite, quando a matriz é
estritamente diagonal dominante: em cada linha, o módulo do elemento da
diagonal supera a soma dos módulos dos demais. Sem essa condição o método pode
convergir ou não. É mais usado em sistemas grandes e esparsos, em que a
eliminação gaussiana, O(n³), sai cara.

Complexidade: O(k · n²) de tempo para k iterações, O(n) de memória extra.
"""

from collections.abc import Sequence
from math import isfinite


def _validar(
    matriz: Sequence[Sequence[float]],
    termos: Sequence[float],
    inicial: Sequence[float],
) -> None:
    """Levanta ``ValueError`` se as dimensões ou os valores forem inválidos."""
    n = len(matriz)
    if n == 0:
        raise ValueError("o sistema não pode ser vazio")
    if any(len(linha) != n for linha in matriz):
        raise ValueError("a matriz deve ser quadrada")
    if len(termos) != n:
        raise ValueError("deve haver um termo independente por equação")
    if len(inicial) != n:
        raise ValueError("o palpite inicial deve ter um valor por incógnita")
    if not all(
        isfinite(valor) for linha in (*matriz, termos, inicial) for valor in linha
    ):
        raise ValueError("todos os valores devem ser finitos")
    if any(matriz[i][i] == 0 for i in range(n)):
        raise ValueError("a diagonal não pode conter zeros")


def eh_diagonal_dominante(matriz: Sequence[Sequence[float]]) -> bool:
    """Indica se ``matriz`` é estritamente diagonal dominante por linhas.

    Quando é, o método de Jacobi converge para qualquer palpite inicial.

    >>> eh_diagonal_dominante([[4, 1], [2, -5]])
    True
    >>> eh_diagonal_dominante([[1, 2], [3, 4]])
    False
    """
    n = len(matriz)
    if any(len(linha) != n for linha in matriz):
        raise ValueError("a matriz deve ser quadrada")
    return all(
        abs(linha[i]) > sum(abs(valor) for j, valor in enumerate(linha) if j != i)
        for i, linha in enumerate(matriz)
    )


def metodo_de_jacobi(
    matriz: Sequence[Sequence[float]],
    termos: Sequence[float],
    inicial: Sequence[float] | None = None,
    tolerancia: float = 1e-10,
    max_iteracoes: int = 1000,
) -> list[float]:
    """Retorna uma aproximação do vetor x que satisfaz ``matriz``·x = ``termos``.

    ``inicial`` é o palpite de partida (zeros, se omitido). A iteração para
    quando a maior variação entre dois passos não passa de ``tolerancia``,
    relativa ao maior módulo de x quando ele é maior que 1. As entradas não são
    modificadas.

    Levanta ``ValueError`` se as entradas forem inválidas, se houver zero na
    diagonal ou se não houver convergência em ``max_iteracoes``.

    >>> [round(valor, 6) for valor in metodo_de_jacobi([[4, 1], [2, 5]], [6, 12])]
    [1.0, 2.0]
    >>> metodo_de_jacobi([[2, 0], [0, 4]], [6, 8])
    [3.0, 2.0]
    >>> metodo_de_jacobi([[1, 2], [3, 1]], [3, 4])
    Traceback (most recent call last):
        ...
    ValueError: o método não convergiu
    """
    if inicial is None:
        inicial = [0.0] * len(matriz)
    _validar(matriz, termos, inicial)
    if not (isfinite(tolerancia) and tolerancia > 0):
        raise ValueError("a tolerância deve ser positiva e finita")
    if max_iteracoes < 1:
        raise ValueError("o número máximo de iterações deve ser positivo")

    n = len(matriz)
    atual = [float(valor) for valor in inicial]
    for _ in range(max_iteracoes):
        proximo = [
            (termos[i] - sum(matriz[i][j] * atual[j] for j in range(n) if j != i))
            / matriz[i][i]
            for i in range(n)
        ]
        if not all(isfinite(valor) for valor in proximo):
            break  # os valores cresceram sem limite: o método divergiu
        variacao = max(abs(novo - velho) for novo, velho in zip(proximo, atual))
        atual = proximo
        if variacao <= tolerancia * max(1.0, *(abs(valor) for valor in atual)):
            return atual
    raise ValueError("o método não convergiu")
