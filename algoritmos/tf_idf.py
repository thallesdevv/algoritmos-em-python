"""Relevância de termos (TF-IDF).

Mede o quanto um termo caracteriza um documento dentro de uma coleção. O peso
é o produto de dois fatores:

- TF (frequência do termo): ocorrências do termo no documento, divididas pelo
  total de termos do documento.
- IDF (frequência inversa nos documentos): ln(N / n), sendo N o número de
  documentos e n o número de documentos que contêm o termo.

Assim, um termo repetido num documento e raro nos outros recebe peso alto,
e um termo presente em todos os documentos recebe peso zero.

Complexidade: O(T) de tempo e de memória para calcular todos os pesos, sendo T
o total de termos da coleção. Uma busca custa O(T + D log D), sendo D o número
de documentos, por causa da ordenação dos resultados.
"""

import math
import re
from collections import Counter
from collections.abc import Sequence


def separar_termos(texto: str) -> list[str]:
    """Retorna as palavras de ``texto`` em minúsculas, sem pontuação.

    >>> separar_termos("O gato, o rato!")
    ['o', 'gato', 'o', 'rato']
    >>> separar_termos("...")
    []
    """
    return re.findall(r"\w+", texto.lower())


def frequencia_dos_termos(termos: Sequence[str]) -> dict[str, float]:
    """Retorna o TF de cada termo: ocorrências divididas pelo total de termos.

    >>> frequencia_dos_termos(["sol", "mar", "sol", "lua"])
    {'sol': 0.5, 'mar': 0.25, 'lua': 0.25}
    >>> frequencia_dos_termos([])
    {}
    """
    return {termo: vezes / len(termos) for termo, vezes in Counter(termos).items()}


def frequencia_inversa(documentos: Sequence[Sequence[str]]) -> dict[str, float]:
    """Retorna o IDF de cada termo que aparece em ``documentos``.

    >>> idf = frequencia_inversa([["sol", "mar"], ["sol", "sol"]])
    >>> idf["sol"]
    0.0
    >>> round(idf["mar"], 4)
    0.6931
    """
    presencas: Counter[str] = Counter()
    for termos in documentos:
        presencas.update(set(termos))
    total = len(documentos)
    return {termo: math.log(total / vezes) for termo, vezes in presencas.items()}


def tf_idf(documentos: Sequence[str]) -> list[dict[str, float]]:
    """Retorna, para cada documento, o peso TF-IDF de cada um de seus termos.

    Levanta ``ValueError`` se não houver documentos.

    >>> pesos = tf_idf(["gato preto", "gato branco"])
    >>> pesos[0]["gato"]
    0.0
    >>> round(pesos[0]["preto"], 4)
    0.3466
    """
    if not documentos:
        raise ValueError("é preciso ter pelo menos um documento")
    colecao = [separar_termos(documento) for documento in documentos]
    idf = frequencia_inversa(colecao)
    return [
        {termo: tf * idf[termo] for termo, tf in frequencia_dos_termos(termos).items()}
        for termos in colecao
    ]


def buscar(consulta: str, documentos: Sequence[str]) -> list[int]:
    """Retorna os índices dos documentos relevantes, do mais ao menos relevante.

    A relevância é a soma dos pesos dos termos da consulta no documento.
    Documentos com relevância zero ficam de fora, e empates mantêm a ordem
    original. Levanta ``ValueError`` se a consulta não tiver termos ou se não
    houver documentos.

    >>> textos = ["o gato dorme", "o cachorro late", "gato e gato"]
    >>> buscar("gato", textos)
    [2, 0]
    >>> buscar("peixe", textos)
    []
    """
    termos = separar_termos(consulta)
    if not termos:
        raise ValueError("a consulta precisa ter pelo menos um termo")
    relevancias = [
        sum(pesos.get(termo, 0.0) for termo in termos) for pesos in tf_idf(documentos)
    ]
    relevantes = [i for i, relevancia in enumerate(relevancias) if relevancia > 0]
    return sorted(relevantes, key=lambda i: relevancias[i], reverse=True)
