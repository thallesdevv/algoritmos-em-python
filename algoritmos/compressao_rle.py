"""Compressão RLE (run-length encoding).

Troca cada sequência de caracteres iguais e consecutivos pela quantidade de
repetições seguida do caractere: ``"AAAB"`` vira ``"3A1B"``. Não há perda de
informação, então a descompressão recupera o texto original.

Funciona bem quando há muitas repetições seguidas. Sem elas, o resultado pode
ter até o dobro do tamanho do original. Como os dígitos indicam as
quantidades, o texto a comprimir não pode conter os caracteres de 0 a 9.

Complexidade: O(n) de tempo e de memória na compressão, e O(n + m) na
descompressão, em que n é o tamanho da entrada e m o do texto recuperado.
"""

DIGITOS = "0123456789"


def comprimir(texto: str) -> str:
    """Retorna ``texto`` comprimido em pares de quantidade e caractere.

    Lança ``ValueError`` se o texto contiver dígitos de 0 a 9.

    >>> comprimir("AAABBC")
    '3A2B1C'
    >>> comprimir("")
    ''
    """
    partes: list[str] = []
    inicio = 0
    for posicao, caractere in enumerate(texto):
        if caractere in DIGITOS:
            raise ValueError("o texto não pode conter dígitos")
        if caractere != texto[inicio]:
            partes.append(f"{posicao - inicio}{texto[inicio]}")
            inicio = posicao
    if texto:
        partes.append(f"{len(texto) - inicio}{texto[inicio]}")
    return "".join(partes)


def descomprimir(comprimido: str) -> str:
    """Recupera o texto original a partir do resultado de ``comprimir``.

    Lança ``ValueError`` se faltar uma quantidade ou um caractere, ou se uma
    quantidade começar com zero.

    >>> descomprimir("3A2B1C")
    'AAABBC'
    >>> descomprimir("12x")
    'xxxxxxxxxxxx'
    """
    partes: list[str] = []
    quantidade = 0
    for caractere in comprimido:
        if caractere in DIGITOS:
            quantidade = quantidade * 10 + int(caractere)
            if quantidade == 0:
                raise ValueError("a quantidade não pode começar com zero")
        elif quantidade == 0:
            raise ValueError(f"falta a quantidade antes de {caractere!r}")
        else:
            partes.append(caractere * quantidade)
            quantidade = 0
    if quantidade:
        raise ValueError("falta o caractere depois da última quantidade")
    return "".join(partes)
