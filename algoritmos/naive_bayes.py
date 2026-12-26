"""Classificador Naive Bayes (multinomial).

Classifica documentos, dados como listas de palavras, pelo teorema de Bayes:
P(classe | documento) é proporcional a P(classe) * P(documento | classe). A
hipótese "ingênua" é que as palavras são independentes entre si dentro de cada
classe, então P(documento | classe) vira o produto das probabilidades de cada
palavra. Ela quase nunca é verdadeira, mas o resultado costuma ser bom na
prática, como em filtros de spam.

Dois cuidados evitam problemas numéricos:

- Suavização de Laplace: soma-se ``alfa`` a cada contagem, para que uma palavra
  nunca vista numa classe não zere o produto inteiro.
- Logaritmos: somam-se logs em vez de multiplicar probabilidades, para que
  documentos longos não cheguem a zero por falta de precisão.

Palavras que não apareceram no treino são ignoradas na previsão.

Complexidade, com n palavras no treino, m no documento, c classes e v palavras
distintas: O(n + c * v) de tempo no treino e O(c * m) por previsão; O(c * v) de
memória.
"""

import math
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class Modelo:
    """Logaritmos das probabilidades aprendidas no treino, por classe."""

    log_classes: dict[str, float]
    log_palavras: dict[str, dict[str, float]]


def treinar(
    documentos: Sequence[Sequence[str]],
    rotulos: Sequence[str],
    alfa: float = 1.0,
) -> Modelo:
    """Conta classes e palavras e retorna o modelo com as probabilidades.

    >>> modelo = treinar([["sol", "mar"], ["neve"]], ["verao", "inverno"])
    >>> round(math.exp(modelo.log_classes["verao"]), 2)
    0.5
    >>> round(math.exp(modelo.log_palavras["verao"]["sol"]), 2)  # (1+1)/(2+3)
    0.4
    >>> treinar([], [])
    Traceback (most recent call last):
        ...
    ValueError: é preciso ao menos um documento
    """
    if not documentos:
        raise ValueError("é preciso ao menos um documento")
    if len(documentos) != len(rotulos):
        raise ValueError("documentos e rótulos devem ter o mesmo tamanho")
    if not (math.isfinite(alfa) and alfa > 0):
        raise ValueError("alfa deve ser positivo e finito")

    documentos_por_classe: dict[str, int] = {}
    contagens: dict[str, dict[str, int]] = {}
    vocabulario: set[str] = set()
    for documento, rotulo in zip(documentos, rotulos):
        _validar_documento(documento)
        documentos_por_classe[rotulo] = documentos_por_classe.get(rotulo, 0) + 1
        contagem = contagens.setdefault(rotulo, {})
        for palavra in documento:
            contagem[palavra] = contagem.get(palavra, 0) + 1
            vocabulario.add(palavra)
    if not vocabulario:
        raise ValueError("os documentos devem ter ao menos uma palavra")

    log_classes = {
        classe: math.log(quantidade / len(documentos))
        for classe, quantidade in documentos_por_classe.items()
    }
    log_palavras = {}
    for classe, contagem in contagens.items():
        total = sum(contagem.values()) + alfa * len(vocabulario)
        log_palavras[classe] = {
            palavra: math.log((contagem.get(palavra, 0) + alfa) / total)
            for palavra in vocabulario
        }
    return Modelo(log_classes, log_palavras)


def calcular_probabilidades(
    modelo: Modelo, documento: Sequence[str]
) -> dict[str, float]:
    """Retorna a probabilidade de cada classe para ``documento``; somam 1.

    >>> modelo = treinar([["sol", "mar"], ["neve"]], ["verao", "inverno"])
    >>> calcular_probabilidades(modelo, [])
    {'verao': 0.5, 'inverno': 0.5}
    >>> probabilidades = calcular_probabilidades(modelo, ["neve"])
    >>> {classe: round(p, 3) for classe, p in probabilidades.items()}
    {'verao': 0.286, 'inverno': 0.714}
    """
    pontuacoes = _pontuar(modelo, documento)
    # Subtrair o maior log antes da exponencial evita que tudo vire zero.
    maior = max(pontuacoes.values())
    pesos = {classe: math.exp(log - maior) for classe, log in pontuacoes.items()}
    soma = sum(pesos.values())
    return {classe: peso / soma for classe, peso in pesos.items()}


def prever(modelo: Modelo, documento: Sequence[str]) -> str:
    """Retorna a classe mais provável; no empate, a que surgiu antes no treino.

    >>> mensagens = ["ganhe dinheiro", "dinheiro facil", "reuniao amanha"]
    >>> rotulos = ["spam", "spam", "normal"]
    >>> modelo = treinar([texto.split() for texto in mensagens], rotulos)
    >>> prever(modelo, ["dinheiro", "agora"])
    'spam'
    >>> prever(modelo, ["reuniao", "amanha"])
    'normal'
    """
    pontuacoes = _pontuar(modelo, documento)
    return max(pontuacoes, key=lambda classe: pontuacoes[classe])


def _pontuar(modelo: Modelo, documento: Sequence[str]) -> dict[str, float]:
    """Soma, para cada classe, o log da classe e os logs das palavras."""
    _validar_documento(documento)
    return {
        classe: log_classe
        + sum(
            modelo.log_palavras[classe][palavra]
            for palavra in documento
            if palavra in modelo.log_palavras[classe]
        )
        for classe, log_classe in modelo.log_classes.items()
    }


def _validar_documento(documento: Sequence[str]) -> None:
    """Recusa texto puro, que seria lido como uma lista de letras."""
    if isinstance(documento, str):
        raise ValueError("o documento deve ser uma lista de palavras, não um texto")
