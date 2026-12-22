"""Busca de padrão KMP (Knuth-Morris-Pratt).

Encontra as ocorrências de um padrão num texto sem nunca voltar atrás no texto.
Antes da busca, calcula para cada posição do padrão o tamanho do maior prefixo
próprio que também é sufixo do trecho lido até ali. Quando um caractere não
confere, essa tabela diz quanto do padrão já está casado e pode ser aproveitado,
em vez de recomeçar a comparação do zero.

Complexidade: O(n + m) de tempo e O(m) de memória, além da lista de resultados,
com n o tamanho do texto e m o tamanho do padrão.
"""


def tabela_de_prefixos(padrao: str) -> list[int]:
    """Calcula a tabela de prefixos (função de falha) de ``padrao``.

    A posição ``i`` guarda o tamanho do maior prefixo próprio de
    ``padrao[:i + 1]`` que também é sufixo desse trecho.

    >>> tabela_de_prefixos("ababaca")
    [0, 0, 1, 2, 3, 0, 1]
    >>> tabela_de_prefixos("aaaa")
    [0, 1, 2, 3]
    """
    tabela = [0] * len(padrao)
    casados = 0
    for i in range(1, len(padrao)):
        while casados > 0 and padrao[i] != padrao[casados]:
            casados = tabela[casados - 1]
        if padrao[i] == padrao[casados]:
            casados += 1
        tabela[i] = casados
    return tabela


def buscar_padrao(texto: str, padrao: str) -> list[int]:
    """Retorna os índices em que ``padrao`` começa em ``texto``, em ordem.

    Ocorrências sobrepostas também são incluídas. Lança ``ValueError`` se o
    padrão for vazio.

    >>> buscar_padrao("abracadabra", "abra")
    [0, 7]
    >>> buscar_padrao("aaaa", "aa")
    [0, 1, 2]
    >>> buscar_padrao("banana", "x")
    []
    """
    if not padrao:
        raise ValueError("o padrão não pode ser vazio")
    tabela = tabela_de_prefixos(padrao)
    ocorrencias = []
    casados = 0
    for i, caractere in enumerate(texto):
        while casados > 0 and caractere != padrao[casados]:
            casados = tabela[casados - 1]
        if caractere == padrao[casados]:
            casados += 1
        if casados == len(padrao):
            ocorrencias.append(i - len(padrao) + 1)
            casados = tabela[casados - 1]
    return ocorrencias
