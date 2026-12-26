"""Matriz de confusão e métricas de classificação.

Compara os rótulos reais com os previstos por um classificador. Na matriz, a
linha é a classe real e a coluna é a prevista: a diagonal guarda os acertos, e o
resto mostra quais classes são confundidas com quais. Dela saem as métricas:

- acurácia: fração de acertos no total;
- precisão de uma classe: dos previstos como ela, quantos eram mesmo;
- revocação de uma classe: dos que eram dela, quantos foram encontrados;
- F1: média harmônica de precisão e revocação, alta só se as duas forem altas;
- F1 macro: média simples do F1 das classes, com o mesmo peso para todas.

A acurácia sozinha engana quando as classes são desbalanceadas: se 99% dos
e-mails são legítimos, prever sempre "legítimo" acerta 99% e não acha um spam.
A revocação da classe "spam", igual a zero, denuncia o problema.

Complexidade, com n amostras e k classes: O(n + k²) de tempo e O(k²) de memória
para montar a matriz. Depois, a acurácia e o F1 macro custam O(k²), e as métricas
de uma classe, O(k).
"""

from collections.abc import Hashable, Sequence

Matriz = Sequence[Sequence[int]]


def listar_classes(
    reais: Sequence[Hashable], previstos: Sequence[Hashable]
) -> list[Hashable]:
    """Retorna as classes distintas, na ordem em que aparecem.

    As classes dos rótulos reais vêm antes das que só existem nos previstos.

    >>> listar_classes(["gato", "cao", "gato"], ["gato", "ave", "cao"])
    ['gato', 'cao', 'ave']
    >>> listar_classes([], [])
    []
    """
    return list(dict.fromkeys([*reais, *previstos]))


def matriz_de_confusao(
    reais: Sequence[Hashable],
    previstos: Sequence[Hashable],
    classes: Sequence[Hashable] | None = None,
) -> list[list[int]]:
    """Conta quantas vezes cada classe real (linha) foi prevista como cada outra.

    ``classes`` define a ordem das linhas e colunas. Sem ela, vale a ordem de
    ``listar_classes``.

    >>> matriz_de_confusao([1, 1, 1, 0, 0], [1, 1, 0, 0, 1], classes=[0, 1])
    [[1, 1], [1, 2]]
    >>> matriz_de_confusao(["a", "b", "c"], ["a", "c", "c"])
    [[1, 0, 0], [0, 0, 1], [0, 0, 1]]
    >>> matriz_de_confusao([1, 0], [1])
    Traceback (most recent call last):
        ...
    ValueError: reais e previstos devem ter o mesmo tamanho
    """
    if len(reais) != len(previstos):
        raise ValueError("reais e previstos devem ter o mesmo tamanho")
    if classes is None:
        classes = listar_classes(reais, previstos)
    posicao = {classe: i for i, classe in enumerate(classes)}
    if len(posicao) != len(classes):
        raise ValueError("as classes não podem se repetir")

    matriz = [[0] * len(classes) for _ in classes]
    for real, previsto in zip(reais, previstos):
        if real not in posicao or previsto not in posicao:
            raise ValueError("há rótulos fora da lista de classes")
        matriz[posicao[real]][posicao[previsto]] += 1
    return matriz


def acuracia(matriz: Matriz) -> float:
    """Retorna a fração de previsões corretas.

    >>> acuracia([[1, 1], [1, 2]])
    0.6
    >>> acuracia([[3, 0], [0, 5]])
    1.0
    """
    total = sum(sum(linha) for linha in matriz)
    if total == 0:
        raise ValueError("a matriz não tem nenhuma amostra")
    return sum(matriz[i][i] for i in range(len(matriz))) / total


def precisao(matriz: Matriz, classe: int) -> float:
    """Retorna a precisão da classe na posição ``classe`` da matriz.

    Se a classe nunca foi prevista, a precisão é 0.0 por convenção.

    >>> precisao([[8, 2], [0, 10]], 0)
    1.0
    >>> precisao([[0, 4], [0, 6]], 0)
    0.0
    """
    _validar_posicao(matriz, classe)
    return _dividir(matriz[classe][classe], sum(linha[classe] for linha in matriz))


def revocacao(matriz: Matriz, classe: int) -> float:
    """Retorna a revocação da classe na posição ``classe`` da matriz.

    Se não há amostras reais da classe, a revocação é 0.0 por convenção.

    >>> revocacao([[8, 2], [0, 10]], 0)
    0.8
    >>> revocacao([[0, 0], [1, 6]], 0)
    0.0
    """
    _validar_posicao(matriz, classe)
    return _dividir(matriz[classe][classe], sum(matriz[classe]))


def f1(matriz: Matriz, classe: int) -> float:
    """Retorna a média harmônica entre precisão e revocação da classe.

    >>> f1([[2, 2], [0, 4]], 1)
    0.8
    >>> f1([[0, 4], [0, 6]], 0)
    0.0
    """
    _validar_posicao(matriz, classe)
    # 2PR / (P + R) simplifica para 2VP / (previstos + reais da classe).
    previstos = sum(linha[classe] for linha in matriz)
    return _dividir(2 * matriz[classe][classe], previstos + sum(matriz[classe]))


def f1_macro(matriz: Matriz) -> float:
    """Retorna a média do F1 de todas as classes, sem ponderar pelo tamanho.

    >>> f1_macro([[3, 0], [0, 5]])
    1.0
    >>> f1_macro([[0, 2], [2, 0]])
    0.0
    """
    if not matriz:
        raise ValueError("a matriz não tem nenhuma classe")
    return sum(f1(matriz, i) for i in range(len(matriz))) / len(matriz)


def _dividir(numerador: int, denominador: int) -> float:
    return numerador / denominador if denominador else 0.0


def _validar_posicao(matriz: Matriz, classe: int) -> None:
    if not 0 <= classe < len(matriz):
        raise ValueError("a posição da classe está fora da matriz")
