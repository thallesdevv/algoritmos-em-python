"""Busca de texto Boyer-Moore-Horspool.

Encontra um padrão num texto comparando a janela da direita para a esquerda.
Quando a comparação termina, o caractere do texto alinhado com o fim do padrão
diz quanto a janela pode avançar: até alinhar com a última ocorrência desse
caractere no padrão (sem contar a posição final) ou, se ele não aparece, o
padrão inteiro. Assim, muitos caracteres do texto nem chegam a ser lidos.

Complexidade, com n = tamanho do texto, m = tamanho do padrão e k = quantidade
de caracteres distintos do padrão: O(m) para montar a tabela, O(n / m) de tempo
no melhor caso e O(n * m) no pior caso. O(k) de memória, fora a lista de
resultados.
"""


def tabela_de_saltos(padrao: str) -> dict[str, int]:
    """Retorna quanto a janela avança para cada caractere do padrão.

    O último caractere só entra na tabela se também aparecer antes do fim.
    Caracteres fora da tabela permitem saltar o padrão inteiro.

    >>> tabela_de_saltos("banana")
    {'b': 5, 'a': 2, 'n': 1}
    >>> tabela_de_saltos("abc")
    {'a': 2, 'b': 1}
    """
    ultimo = len(padrao) - 1
    return {padrao[i]: ultimo - i for i in range(ultimo)}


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

    tamanho = len(padrao)
    saltos = tabela_de_saltos(padrao)
    ocorrencias = []
    inicio = 0
    while inicio <= len(texto) - tamanho:
        i = tamanho - 1
        while i >= 0 and texto[inicio + i] == padrao[i]:
            i -= 1
        if i < 0:
            ocorrencias.append(inicio)
        inicio += saltos.get(texto[inicio + tamanho - 1], tamanho)
    return ocorrencias
