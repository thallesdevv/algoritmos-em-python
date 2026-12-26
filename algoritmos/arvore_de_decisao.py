"""Árvore de decisão (CART para classificação).

Classifica pontos numéricos por uma sequência de perguntas do tipo "o atributo
j é menor ou igual a x?". Cada resposta leva a um ramo, e cada folha guarda uma
classe.

O treino é guloso: em cada nó, testa todos os atributos e todos os cortes entre
valores vizinhos e fica com o que deixa os dois lados mais puros. A pureza é
medida pelo índice de Gini, 1 - soma(p²), em que p é a proporção de cada classe:
0 significa que só há uma classe. A divisão se repete em cada lado até o nó
ficar puro, não haver mais como separar os pontos ou a árvore atingir a
profundidade máxima. Limitar a profundidade evita que ela decore o treino.

Em cada nó, os pontos são ordenados uma vez por atributo e as contagens de cada
lado são atualizadas conforme o corte avança, sem recontar tudo.

Complexidade, com n pontos, d atributos, c classes e profundidade p:
O(p * d * n * (log n + c)) de tempo no treino e O(p) por previsão; O(n * p) de
memória no pior caso.
"""

import math
from collections.abc import Sequence
from dataclasses import dataclass

Ponto = Sequence[float]


@dataclass(frozen=True)
class Folha:
    """Fim de um caminho: a classe prevista."""

    classe: str


@dataclass(frozen=True)
class Divisao:
    """Pergunta de um nó: vai à esquerda se ``ponto[atributo] <= limiar``."""

    atributo: int
    limiar: float
    esquerda: "Folha | Divisao"
    direita: "Folha | Divisao"


Arvore = Folha | Divisao


def indice_gini(contagens: dict[str, int]) -> float:
    """Retorna a impureza de Gini das ``contagens`` de cada classe.

    >>> indice_gini({"a": 4})
    0.0
    >>> indice_gini({"a": 2, "b": 2})
    0.5
    """
    total = sum(contagens.values())
    if total <= 0:
        raise ValueError("é preciso ao menos um elemento")
    return 1 - sum((quantidade / total) ** 2 for quantidade in contagens.values())


def treinar(
    pontos: Sequence[Ponto],
    rotulos: Sequence[str],
    profundidade_maxima: int = 10,
) -> Arvore:
    """Constrói a árvore; profundidade 0 produz uma única folha.

    >>> treinar([[1], [2], [8], [9]], ["baixo", "baixo", "alto", "alto"])
    Divisao(atributo=0, limiar=5.0, esquerda=Folha(classe='baixo'), direita=Folha(classe='alto'))
    >>> treinar([[1], [2], [3]], ["a", "b", "b"], profundidade_maxima=0)
    Folha(classe='b')
    >>> treinar([], [])
    Traceback (most recent call last):
        ...
    ValueError: é preciso ao menos um ponto
    """
    if not pontos:
        raise ValueError("é preciso ao menos um ponto")
    if len(pontos) != len(rotulos):
        raise ValueError("pontos e rótulos devem ter o mesmo tamanho")
    if profundidade_maxima < 0:
        raise ValueError("a profundidade máxima não pode ser negativa")
    dimensao = len(pontos[0])
    if dimensao == 0:
        raise ValueError("os pontos devem ter ao menos um atributo")
    for ponto in pontos:
        if len(ponto) != dimensao:
            raise ValueError("todos os pontos devem ter a mesma dimensão")
        if not all(math.isfinite(valor) for valor in ponto):
            raise ValueError("os atributos devem ser números finitos")
    return _construir(pontos, rotulos, profundidade_maxima)


def prever(arvore: Arvore, ponto: Ponto) -> str:
    """Desce pela árvore e retorna a classe da folha alcançada.

    >>> pontos = [[0, 0], [0, 1], [1, 0], [1, 1]]
    >>> arvore = treinar(pontos, ["nao", "sim", "sim", "nao"])  # XOR
    >>> prever(arvore, [0, 1])
    'sim'
    >>> prever(arvore, [1, 1])
    'nao'
    """
    while isinstance(arvore, Divisao):
        if arvore.atributo >= len(ponto):
            raise ValueError("o ponto tem menos atributos que os do treino")
        if ponto[arvore.atributo] <= arvore.limiar:
            arvore = arvore.esquerda
        else:
            arvore = arvore.direita
    return arvore.classe


def _construir(
    pontos: Sequence[Ponto], rotulos: Sequence[str], profundidade: int
) -> Arvore:
    """Divide os pontos recursivamente até chegar às folhas."""
    contagens = _contar(rotulos)
    corte = None
    if profundidade > 0 and len(contagens) > 1:
        corte = _melhor_corte(pontos, rotulos)
    if corte is None:
        # No empate, max fica com a classe que apareceu primeiro.
        return Folha(max(contagens, key=lambda classe: contagens[classe]))

    atributo, limiar = corte
    lados: tuple[list[int], list[int]] = ([], [])
    for indice, ponto in enumerate(pontos):
        lados[ponto[atributo] > limiar].append(indice)
    esquerda, direita = (
        _construir(
            [pontos[i] for i in lado], [rotulos[i] for i in lado], profundidade - 1
        )
        for lado in lados
    )
    return Divisao(atributo, limiar, esquerda, direita)


def _melhor_corte(
    pontos: Sequence[Ponto], rotulos: Sequence[str]
) -> tuple[int, float] | None:
    """Retorna (atributo, limiar) de menor impureza, ou None se não há corte.

    Um corte que não reduz a impureza também é aceito: no XOR, por exemplo, o
    ganho só aparece na divisão seguinte.
    """
    total = len(pontos)
    melhor = None
    menor_impureza = math.inf
    for atributo in range(len(pontos[0])):
        ordem = sorted(range(total), key=lambda i: pontos[i][atributo])
        esquerda: dict[str, int] = {}
        direita = _contar(rotulos)
        for posicao in range(1, total):
            rotulo = rotulos[ordem[posicao - 1]]
            esquerda[rotulo] = esquerda.get(rotulo, 0) + 1
            direita[rotulo] -= 1
            anterior = pontos[ordem[posicao - 1]][atributo]
            atual = pontos[ordem[posicao]][atributo]
            if anterior == atual:
                continue  # valores iguais não podem ficar em lados diferentes
            impureza = (
                posicao * indice_gini(esquerda)
                + (total - posicao) * indice_gini(direita)
            ) / total
            if impureza < menor_impureza:
                menor_impureza = impureza
                melhor = (atributo, _ponto_medio(anterior, atual))
    return melhor


def _ponto_medio(menor: float, maior: float) -> float:
    """Retorna um limiar que separa os dois valores, mesmo com arredondamento."""
    meio = menor / 2 + maior / 2
    return meio if menor <= meio < maior else menor


def _contar(rotulos: Sequence[str]) -> dict[str, int]:
    """Conta quantas vezes cada classe aparece."""
    contagens: dict[str, int] = {}
    for rotulo in rotulos:
        contagens[rotulo] = contagens.get(rotulo, 0) + 1
    return contagens
