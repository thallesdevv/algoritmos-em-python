"""Perceptron.

Classificador linear binário criado por Frank Rosenblatt, base das redes
neurais. O neurônio soma as características ponderadas, z = p1*x1 + p2*x2 +
... + viés, e responde 1 se z >= 0 ou 0 caso contrário.

O treino percorre as amostras uma a uma e só corrige o modelo quando ele erra:
os pesos se aproximam da amostra se ela deveria ser 1 e se afastam se deveria
ser 0. Se existir uma reta (ou hiperplano) que separe as duas classes, o número
de correções é finito e o treino para sozinho ao completar uma época sem erros.
Se não existir, como na função XOR, os pesos oscilam até o limite de épocas.

Complexidade, com n amostras, d características e e épocas: O(e * n * d) de
tempo no treino e O(d) por previsão; O(d) de memória além dos dados.
"""

import math
from collections.abc import Sequence


def treinar(
    amostras: Sequence[Sequence[float]],
    rotulos: Sequence[int],
    taxa: float = 1.0,
    epocas: int = 1000,
) -> tuple[list[float], float]:
    """Ajusta o modelo e retorna ``(pesos, vies)``.

    >>> treinar([[-1], [1]], [0, 1])
    ([1.0], -1.0)
    >>> entradas = [[0, 0], [0, 1], [1, 0], [1, 1]]
    >>> pesos, vies = treinar(entradas, [0, 0, 0, 1])  # função E (AND)
    >>> [prever(pesos, vies, entrada) for entrada in entradas]
    [0, 0, 0, 1]
    >>> treinar([[1], [2]], [0, 2])
    Traceback (most recent call last):
        ...
    ValueError: os rótulos devem ser 0 ou 1
    """
    _validar_dados(amostras, rotulos)
    if not (math.isfinite(taxa) and taxa > 0):
        raise ValueError("a taxa de aprendizado deve ser positiva e finita")
    if epocas < 0:
        raise ValueError("o número de épocas não pode ser negativo")

    pesos = [0.0] * len(amostras[0])
    vies = 0.0
    for _ in range(epocas):
        houve_erro = False
        for amostra, rotulo in zip(amostras, rotulos):
            erro = rotulo - prever(pesos, vies, amostra)
            if erro == 0:
                continue
            houve_erro = True
            for j, valor in enumerate(amostra):
                pesos[j] += taxa * erro * valor
            vies += taxa * erro
        if not houve_erro:
            break
    return pesos, vies


def prever(pesos: Sequence[float], vies: float, amostra: Sequence[float]) -> int:
    """Retorna a classe (0 ou 1) de ``amostra``.

    >>> prever([1.0, 1.0], -1.5, [1, 1])
    1
    >>> prever([1.0, 1.0], -1.5, [1, 0])
    0
    """
    if len(pesos) != len(amostra):
        raise ValueError("a amostra deve ter a mesma dimensão do modelo")
    z = sum(peso * valor for peso, valor in zip(pesos, amostra)) + vies
    return int(z >= 0)


def contar_erros(
    pesos: Sequence[float],
    vies: float,
    amostras: Sequence[Sequence[float]],
    rotulos: Sequence[int],
) -> int:
    """Conta as amostras classificadas errado; 0 indica separação perfeita.

    >>> contar_erros([1.0], 0.0, [[-1], [1]], [0, 1])
    0
    >>> contar_erros([1.0], 0.0, [[-1], [1]], [1, 1])
    1
    """
    _validar_dados(amostras, rotulos)
    return sum(
        prever(pesos, vies, amostra) != rotulo
        for amostra, rotulo in zip(amostras, rotulos)
    )


def _validar_dados(
    amostras: Sequence[Sequence[float]], rotulos: Sequence[int]
) -> None:
    """Lança ``ValueError`` se os dados não puderem ser usados pelo modelo."""
    if not amostras:
        raise ValueError("é preciso ao menos uma amostra")
    if len(amostras) != len(rotulos):
        raise ValueError("amostras e rótulos devem ter o mesmo tamanho")
    dimensao = len(amostras[0])
    if dimensao == 0:
        raise ValueError("as amostras devem ter ao menos uma característica")
    if any(len(amostra) != dimensao for amostra in amostras):
        raise ValueError("todas as amostras devem ter a mesma dimensão")
    if not all(math.isfinite(valor) for amostra in amostras for valor in amostra):
        raise ValueError("os valores devem ser números finitos")
    if any(rotulo not in (0, 1) for rotulo in rotulos):
        raise ValueError("os rótulos devem ser 0 ou 1")
