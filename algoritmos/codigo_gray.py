"""Código de Gray.

Ordena os números binários de modo que dois vizinhos difiram em exatamente um
bit. O código de ``n`` é ``n XOR (n >> 1)``: cada bit do resultado diz se o bit
correspondente de ``n`` é diferente do bit à sua esquerda. Para voltar, cada
bit do número original é o XOR de todos os bits do código a partir daquela
posição para a esquerda, o que se obtém acumulando os deslocamentos do código.

A sequência também é cíclica: o último código difere do primeiro em um só bit.

Complexidade, para números de b bits: a codificação faz O(1) operações
inteiras e a decodificação faz O(b), ambas com O(1) inteiros de memória. Gerar
a sequência completa custa O(2^b) de tempo e de memória.
"""


def codificar_gray(numero: int) -> int:
    """Retorna o código de Gray de ``numero``.

    >>> codificar_gray(2)
    3
    >>> [codificar_gray(n) for n in range(8)]
    [0, 1, 3, 2, 6, 7, 5, 4]
    """
    if numero < 0:
        raise ValueError("o número não pode ser negativo")
    return numero ^ (numero >> 1)


def decodificar_gray(codigo: int) -> int:
    """Retorna o número cujo código de Gray é ``codigo``.

    >>> decodificar_gray(3)
    2
    >>> decodificar_gray(codificar_gray(1234))
    1234
    """
    if codigo < 0:
        raise ValueError("o código não pode ser negativo")
    numero = 0
    while codigo:
        numero ^= codigo
        codigo >>= 1
    return numero


def sequencia_gray(bits: int) -> list[str]:
    """Retorna os 2^bits códigos de Gray, em ordem, como textos binários.

    Com zero bits existe um único código, o texto vazio.

    >>> sequencia_gray(2)
    ['00', '01', '11', '10']
    >>> sequencia_gray(3)
    ['000', '001', '011', '010', '110', '111', '101', '100']
    """
    if bits < 0:
        raise ValueError("a quantidade de bits não pode ser negativa")
    if bits == 0:
        return [""]
    return [format(codificar_gray(n), f"0{bits}b") for n in range(1 << bits)]
