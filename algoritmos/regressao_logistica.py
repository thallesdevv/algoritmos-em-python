"""Regressão logística.

Classifica amostras em duas classes (0 ou 1). O modelo faz uma soma ponderada
das características, z = p1*x1 + p2*x2 + ... + viés, e a converte numa
probabilidade com a função sigmoide, 1 / (1 + e^-z).

Os pesos começam em zero e são ajustados por gradiente descendente: a cada
época, calcula-se o erro (probabilidade prevista menos rótulo) de todas as
amostras e os pesos dão um passo na direção que reduz a entropia cruzada média.
Como essa função de custo é convexa, não há mínimos locais ruins; ainda assim,
uma taxa de aprendizado grande demais pode impedir a convergência.

Complexidade, com n amostras, d características e e épocas: O(e * n * d) de
tempo no treino e O(d) por previsão; O(d) de memória além dos dados.
"""

import math
from collections.abc import Sequence


def sigmoide(z: float) -> float:
    """Converte qualquer número real num valor entre 0 e 1.

    >>> sigmoide(0)
    0.5
    >>> round(sigmoide(2), 4)
    0.8808
    >>> sigmoide(-1000)
    0.0
    """
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    # Forma equivalente que evita estouro em e^-z quando z é muito negativo.
    exponencial = math.exp(z)
    return exponencial / (1 + exponencial)


def treinar(
    amostras: Sequence[Sequence[float]],
    rotulos: Sequence[int],
    taxa: float = 0.1,
    epocas: int = 1000,
) -> tuple[list[float], float]:
    """Ajusta o modelo e retorna ``(pesos, vies)``.

    >>> pesos, vies = treinar([[0], [1], [3], [4]], [0, 0, 1, 1])
    >>> [prever_classe(pesos, vies, [x]) for x in (0, 1, 3, 4)]
    [0, 0, 1, 1]
    >>> treinar([[1, 2]], [1], epocas=0)
    ([0.0, 0.0], 0.0)
    >>> treinar([[1], [2]], [0, 2])
    Traceback (most recent call last):
        ...
    ValueError: os rótulos devem ser 0 ou 1
    """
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
    if taxa <= 0:
        raise ValueError("a taxa de aprendizado deve ser positiva")
    if epocas < 0:
        raise ValueError("o número de épocas não pode ser negativo")

    pesos = [0.0] * dimensao
    vies = 0.0
    passo = taxa / len(amostras)
    for _ in range(epocas):
        gradiente_pesos = [0.0] * dimensao
        gradiente_vies = 0.0
        for amostra, rotulo in zip(amostras, rotulos):
            erro = prever_probabilidade(pesos, vies, amostra) - rotulo
            gradiente_vies += erro
            for j, valor in enumerate(amostra):
                gradiente_pesos[j] += erro * valor
        for j in range(dimensao):
            pesos[j] -= passo * gradiente_pesos[j]
        vies -= passo * gradiente_vies
    return pesos, vies


def prever_probabilidade(
    pesos: Sequence[float], vies: float, amostra: Sequence[float]
) -> float:
    """Retorna a probabilidade de ``amostra`` pertencer à classe 1.

    >>> prever_probabilidade([1.0, -1.0], 0.0, [3, 3])
    0.5
    >>> round(prever_probabilidade([2.0], -1.0, [1]), 4)
    0.7311
    """
    if len(pesos) != len(amostra):
        raise ValueError("a amostra deve ter a mesma dimensão do modelo")
    return sigmoide(sum(peso * valor for peso, valor in zip(pesos, amostra)) + vies)


def prever_classe(
    pesos: Sequence[float],
    vies: float,
    amostra: Sequence[float],
    limiar: float = 0.5,
) -> int:
    """Retorna 1 se a probabilidade atingir ``limiar``; senão, 0.

    >>> prever_classe([2.0], -1.0, [1])
    1
    >>> prever_classe([2.0], -1.0, [1], limiar=0.9)
    0
    """
    if not 0 <= limiar <= 1:
        raise ValueError("o limiar deve estar entre 0 e 1")
    return int(prever_probabilidade(pesos, vies, amostra) >= limiar)
