"""Método da potência.

Encontra o autovalor de maior módulo de uma matriz quadrada A e um autovetor
associado, isto é, um número λ e um vetor v não nulo tais que A·v = λ·v.

Todo vetor inicial pode ser visto como uma soma de componentes nas direções dos
autovetores (se A for diagonalizável). Cada multiplicação por A amplia a
componente i por λ_i, então a do autovalor de maior módulo acaba dominando as
outras. Basta multiplicar repetidamente, normalizando o vetor a cada passo para
os valores não crescerem nem sumirem. O autovalor é estimado pelo quociente de
Rayleigh, v·(A·v) para v unitário.

O erro cai a cada passo por um fator próximo de |λ2| / |λ1|, a razão entre os
dois maiores módulos. Se houver empate entre autovalores diferentes, como 3 e
-3 ou um par complexo conjugado, o método não converge. O palpite também
precisa ter alguma componente na direção dominante; por isso o palpite padrão é
pseudoaleatório, e não um vetor de uns, que é ortogonal a ela em várias
matrizes comuns.

Complexidade: O(k · n²) de tempo para k iterações, O(n) de memória extra.
"""

import random
from collections.abc import Sequence
from math import hypot, isfinite


def _validar(matriz: Sequence[Sequence[float]], inicial: Sequence[float]) -> None:
    """Levanta ``ValueError`` se as dimensões ou os valores forem inválidos."""
    n = len(matriz)
    if n == 0:
        raise ValueError("a matriz não pode ser vazia")
    if any(len(linha) != n for linha in matriz):
        raise ValueError("a matriz deve ser quadrada")
    if len(inicial) != n:
        raise ValueError("o palpite inicial deve ter um valor por linha da matriz")
    if not all(isfinite(valor) for linha in (*matriz, inicial) for valor in linha):
        raise ValueError("todos os valores devem ser finitos")
    if not any(inicial):
        raise ValueError("o palpite inicial não pode ser o vetor nulo")


def _normalizar(vetor: Sequence[float]) -> list[float]:
    """Retorna o vetor unitário na direção de ``vetor``, que não pode ser nulo.

    >>> _normalizar([3, 4])
    [0.6, 0.8]
    >>> _normalizar([0, -2])
    [0.0, -1.0]
    """
    norma = hypot(*vetor)
    return [valor / norma for valor in vetor]


def metodo_da_potencia(
    matriz: Sequence[Sequence[float]],
    inicial: Sequence[float] | None = None,
    tolerancia: float = 1e-10,
    max_iteracoes: int = 10_000,
) -> tuple[float, list[float]]:
    """Retorna o autovalor de maior módulo de ``matriz`` e um autovetor unitário.

    ``inicial`` é o palpite para o autovetor (pseudoaleatório e sempre igual
    para o mesmo tamanho, se omitido). Se ele não tiver componente na direção
    dominante, o resultado pode ser outro autovalor. O sentido do autovetor é
    arbitrário, já que v e -v servem igualmente.

    A iteração para quando a norma de A·v - λ·v não passa de ``tolerancia``
    vezes a norma de A·v. As entradas não são modificadas.

    Levanta ``ValueError`` se as entradas forem inválidas ou se não houver
    convergência em ``max_iteracoes``.

    >>> autovalor, autovetor = metodo_da_potencia([[2, 0], [0, 1]])
    >>> round(autovalor, 6), [round(valor, 6) for valor in autovetor]
    (2.0, [1.0, 0.0])
    >>> round(metodo_da_potencia([[2, -1], [-1, 2]])[0], 6)
    3.0
    >>> metodo_da_potencia([[0, -1], [1, 0]])
    Traceback (most recent call last):
        ...
    ValueError: o método não convergiu
    """
    if inicial is None:
        gerador = random.Random(0)
        inicial = [gerador.uniform(0.5, 1.5) for _ in matriz]
    _validar(matriz, inicial)
    if not (isfinite(tolerancia) and tolerancia > 0):
        raise ValueError("a tolerância deve ser positiva e finita")
    if max_iteracoes < 1:
        raise ValueError("o número máximo de iterações deve ser positivo")

    vetor = _normalizar(inicial)
    for _ in range(max_iteracoes):
        produto = [sum(a * v for a, v in zip(linha, vetor)) for linha in matriz]
        norma = hypot(*produto)
        if norma == 0:
            return 0.0, vetor  # A·v = 0: v é autovetor do autovalor zero
        if not isfinite(norma):
            raise ValueError("os valores da matriz são grandes demais")
        autovalor = sum(v * p for v, p in zip(vetor, produto))
        residuo = hypot(*(p - autovalor * v for v, p in zip(vetor, produto)))
        if residuo <= tolerancia * norma:
            return autovalor, vetor
        vetor = _normalizar(produto)
    raise ValueError("o método não convergiu")
