"""Cifra de Hill.

Cifra blocos de letras com álgebra linear. Cada letra vira um número de 0 a 25
(A = 0, B = 1, ...), a chave vira uma matriz quadrada m x m e cada bloco de m
letras é multiplicado por essa matriz, com as contas feitas módulo 26. Para
decifrar, multiplica-se pela matriz inversa módulo 26.

Nem toda matriz serve de chave: ela só tem inversa módulo 26 quando o seu
determinante não é divisível por 2 nem por 13.

Cada letra cifrada depende do bloco inteiro, o que esconde a frequência das
letras isoladas. Mas a cifra é linear: com alguns blocos conhecidos do texto
original, um sistema de equações revela a chave. Tem valor histórico e
didático, não oferece segurança real.

Complexidade: O(n * m + m^3) de tempo e O(n + m^2) de memória, para um texto de
tamanho n e uma matriz m x m. O termo m^3 vem do cálculo da inversa.
"""

import unicodedata
from math import gcd, isqrt

MODULO = 26
ENCHIMENTO = "X"

Matriz = list[list[int]]


def _normalizar(texto: str) -> str:
    """Deixa só letras de A a Z, maiúsculas e sem acentos.

    >>> _normalizar("Olá, você!")
    'OLAVOCE'
    >>> _normalizar("123")
    ''
    """
    letras = []
    for caractere in unicodedata.normalize("NFD", texto).upper():
        if "A" <= caractere <= "Z":
            letras.append(caractere)
        elif caractere.isalpha():
            raise ValueError(f"letra fora do alfabeto latino: {caractere!r}")
    return "".join(letras)


def _para_numeros(letras: str) -> list[int]:
    """Converte letras de A a Z em números de 0 a 25.

    >>> _para_numeros("ABZ")
    [0, 1, 25]
    >>> _para_numeros("")
    []
    """
    return [ord(letra) - ord("A") for letra in letras]


def montar_matriz(chave: str) -> Matriz:
    """Distribui as letras da chave numa matriz quadrada, linha por linha.

    A quantidade de letras precisa ser um quadrado perfeito (4, 9, 16...).

    >>> montar_matriz("hill")
    [[7, 8], [11, 11]]
    >>> montar_matriz("GYBNQKURP")
    [[6, 24, 1], [13, 16, 10], [20, 17, 15]]
    """
    numeros = _para_numeros(_normalizar(chave))
    ordem = isqrt(len(numeros))
    if ordem == 0 or ordem * ordem != len(numeros):
        raise ValueError(
            "a quantidade de letras da chave precisa ser um quadrado perfeito"
        )
    return [numeros[i : i + ordem] for i in range(0, len(numeros), ordem)]


def inverter_matriz(matriz: Matriz) -> Matriz:
    """Retorna a inversa de uma matriz quadrada módulo 26.

    Usa eliminação de Gauss-Jordan. Como 26 não é primo, uma coluna pode não ter
    nenhum número com inverso mesmo quando a matriz é inversível. Por isso, os
    elementos abaixo do pivô são zerados com o algoritmo de Euclides aplicado às
    linhas, que deixa no pivô o MDC da coluna.

    >>> inverter_matriz([[7, 8], [11, 11]])
    [[25, 22], [1, 23]]
    >>> inverter_matriz([[2, 4], [6, 8]])
    Traceback (most recent call last):
        ...
    ValueError: a matriz da chave não tem inversa módulo 26
    """
    ordem = len(matriz)
    if ordem == 0 or any(len(linha) != ordem for linha in matriz):
        raise ValueError("a matriz precisa ser quadrada e não vazia")

    # Matriz aumentada: a original à esquerda e a identidade à direita.
    aumentada = [
        [valor % MODULO for valor in linha] + [int(i == j) for j in range(ordem)]
        for i, linha in enumerate(matriz)
    ]

    def subtrair(destino: int, origem: int, fator: int) -> None:
        aumentada[destino] = [
            (a - fator * b) % MODULO
            for a, b in zip(aumentada[destino], aumentada[origem])
        ]

    for coluna in range(ordem):
        for linha in range(coluna + 1, ordem):
            while aumentada[linha][coluna] != 0:
                quociente = aumentada[coluna][coluna] // aumentada[linha][coluna]
                subtrair(coluna, linha, quociente)
                aumentada[coluna], aumentada[linha] = (
                    aumentada[linha],
                    aumentada[coluna],
                )

        pivo = aumentada[coluna][coluna]
        if gcd(pivo, MODULO) != 1:
            raise ValueError("a matriz da chave não tem inversa módulo 26")
        inverso = pow(pivo, -1, MODULO)
        aumentada[coluna] = [valor * inverso % MODULO for valor in aumentada[coluna]]

        for linha in range(coluna):
            subtrair(linha, coluna, aumentada[linha][coluna])

    return [linha[ordem:] for linha in aumentada]


def _multiplicar_blocos(letras: str, matriz: Matriz) -> str:
    """Multiplica a matriz por cada bloco de letras, módulo 26.

    >>> _multiplicar_blocos("HELP", [[1, 0], [0, 1]])
    'HELP'
    >>> _multiplicar_blocos("HELP", [[0, 1], [1, 0]])
    'EHPL'
    """
    numeros = _para_numeros(letras)
    ordem = len(matriz)
    resultado = []
    for inicio in range(0, len(numeros), ordem):
        bloco = numeros[inicio : inicio + ordem]
        for linha in matriz:
            soma = sum(a * b for a, b in zip(linha, bloco))
            resultado.append(chr(soma % MODULO + ord("A")))
    return "".join(resultado)


def cifrar(texto: str, chave: str) -> str:
    """Cifra ``texto`` com ``chave``. Espaços, números e pontuação são descartados.

    O último bloco é completado com X. Uma chave sem inversa é recusada, porque
    o texto cifrado com ela não poderia ser decifrado.

    >>> cifrar("act", "GYBNQKURP")
    'POH'
    >>> cifrar("", "hill")
    ''
    """
    matriz = montar_matriz(chave)
    inverter_matriz(matriz)  # lança ValueError se a chave não tiver inversa
    letras = _normalizar(texto)
    letras += ENCHIMENTO * (-len(letras) % len(matriz))
    return _multiplicar_blocos(letras, matriz)


def decifrar(texto_cifrado: str, chave: str) -> str:
    """Desfaz ``cifrar``.

    As letras X do enchimento continuam no resultado, porque não há como
    distingui-las das letras originais.

    >>> decifrar("POH", "GYBNQKURP")
    'ACT'
    >>> decifrar(cifrar("sol", "hill"), "hill")
    'SOLX'
    """
    inversa = inverter_matriz(montar_matriz(chave))
    letras = _normalizar(texto_cifrado)
    if len(letras) % len(inversa) != 0:
        raise ValueError(
            "o tamanho do texto cifrado precisa ser múltiplo da ordem da matriz"
        )
    return _multiplicar_blocos(letras, inversa)
