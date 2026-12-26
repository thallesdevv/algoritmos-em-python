"""Função Z.

Para cada posição i de um texto, a função Z diz quantos caracteres a partir de
i coincidem com o começo do próprio texto. O cálculo guarda o trecho
[esquerda, direita) mais à direita que já se sabe ser igual a um prefixo.
Dentro dele, o valor de uma posição é aproveitado da posição correspondente no
prefixo, e só os caracteres além de ``direita`` precisam ser comparados.

Para buscar um padrão, calcula-se a função Z de padrão + texto: há uma
ocorrência em cada posição do texto cujo valor é pelo menos o tamanho do padrão.

Complexidade, com n = tamanho do texto e m = tamanho do padrão: O(n) de tempo e
memória para a função Z, O(n + m) de tempo e memória para a busca.
"""


def funcao_z(texto: str) -> list[int]:
    """Retorna, para cada posição, o tamanho do maior prefixo que começa nela.

    Por convenção, o valor da posição 0 é o tamanho do texto inteiro.

    >>> funcao_z("aabxaab")
    [7, 1, 0, 0, 3, 1, 0]
    >>> funcao_z("aaaa")
    [4, 3, 2, 1]
    >>> funcao_z("")
    []
    """
    n = len(texto)
    if n == 0:
        return []

    z = [0] * n
    z[0] = n
    esquerda = direita = 0
    for i in range(1, n):
        if i < direita:
            z[i] = min(direita - i, z[i - esquerda])
        while i + z[i] < n and texto[z[i]] == texto[i + z[i]]:
            z[i] += 1
        if i + z[i] > direita:
            esquerda, direita = i, i + z[i]
    return z


def buscar_todas(texto: str, padrao: str) -> list[int]:
    """Retorna os índices de todas as ocorrências, inclusive as sobrepostas.

    Lança ``ValueError`` se o padrão for vazio.

    >>> buscar_todas("banana", "ana")
    [1, 3]
    >>> buscar_todas("banana", "uva")
    []
    """
    if not padrao:
        raise ValueError("o padrão não pode ser vazio")

    # Não é preciso um separador: um valor maior que o tamanho do padrão
    # também indica que o padrão inteiro coincidiu.
    tamanho = len(padrao)
    z = funcao_z(padrao + texto)
    return [i - tamanho for i in range(tamanho, len(z)) if z[i] >= tamanho]
