"""Cifra de transposição colunar.

Em vez de trocar as letras por outras, muda a posição delas. O texto é escrito
linha a linha numa grade com uma coluna para cada letra da chave. Depois, as
colunas são lidas de cima para baixo, na ordem alfabética das letras da chave.
Letras repetidas na chave são desempatadas da esquerda para a direita.

Exemplo com a chave "cab", que lê primeiro a coluna "a", depois "b" e "c":

    c a b
    -----
    s e g
    r e d      cifrado: "ee" + "gd" + "sro"
    o

A última linha pode ficar incompleta, sem letras de preenchimento. Para
decifrar, basta calcular quantos caracteres cada coluna tem.

Todos os caracteres são transpostos, inclusive espaços e pontuação. Como as
letras não mudam, a frequência delas continua a mesma do texto original, o que
ajuda a quebrar a cifra: serve para estudo, não para proteger dados.

Complexidade: O(n + k log k) de tempo e O(n + k) de memória, com n o tamanho do
texto e k o da chave.
"""


def _ordem_das_colunas(chave: str) -> list[int]:
    """Retorna os índices das colunas na ordem em que devem ser lidas.

    >>> _ordem_das_colunas("ZEBRAS")
    [4, 2, 1, 3, 5, 0]
    >>> _ordem_das_colunas("aba")
    [0, 2, 1]
    >>> _ordem_das_colunas("a1")
    Traceback (most recent call last):
        ...
    ValueError: a chave deve ter só letras de A a Z, sem acentos
    """
    if not chave:
        raise ValueError("a chave não pode ser vazia")
    if not (chave.isascii() and chave.isalpha()):
        raise ValueError("a chave deve ter só letras de A a Z, sem acentos")
    letras = chave.lower()
    # A ordenação é estável: letras iguais mantêm a ordem da esquerda para a direita.
    return sorted(range(len(letras)), key=lambda coluna: letras[coluna])


def cifrar(texto: str, chave: str) -> str:
    """Cifra ``texto`` com a ``chave``, que não diferencia maiúsculas.

    Lança ``ValueError`` se a chave for vazia ou tiver algo além de letras de
    A a Z.

    >>> cifrar("segredo", "cab")
    'eegdsro'
    >>> cifrar("WEAREDISCOVEREDFLEEATONCE", "ZEBRAS")
    'EVLNACDTESEAROFODEECWIREE'
    """
    ordem = _ordem_das_colunas(chave)
    return "".join(texto[coluna :: len(ordem)] for coluna in ordem)


def decifrar(texto: str, chave: str) -> str:
    """Recupera o texto original cifrado com a mesma ``chave``.

    Lança ``ValueError`` nos mesmos casos de :func:`cifrar`.

    >>> decifrar("eegdsro", "cab")
    'segredo'
    >>> decifrar("EVLNACDTESEAROFODEECWIREE", "ZEBRAS")
    'WEAREDISCOVEREDFLEEATONCE'
    """
    ordem = _ordem_das_colunas(chave)
    linhas_completas, sobra = divmod(len(texto), len(ordem))
    original = [""] * len(texto)
    inicio = 0
    for coluna in ordem:
        # As primeiras colunas têm um caractere a mais se a última linha é incompleta.
        altura = linhas_completas + (1 if coluna < sobra else 0)
        for linha in range(altura):
            original[linha * len(ordem) + coluna] = texto[inicio + linha]
        inicio += altura
    return "".join(original)
