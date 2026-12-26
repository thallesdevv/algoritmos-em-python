"""Maior substring palíndroma (Manacher).

Encontra o maior trecho do texto que é igual lido de trás para frente.
Testar cada centro e expandir para os lados custa O(n²) no pior caso. O
algoritmo de Manacher aproveita a simetria: dentro de um palíndromo já
conhecido, o lado direito espelha o esquerdo, então o resultado de um centro
espelhado serve de ponto de partida e só o que passa da borda é comparado.

Para tratar tamanhos pares e ímpares do mesmo jeito, um separador é colocado
entre os caracteres: "abba" vira "|a|b|b|a|", em que todo palíndromo tem um
centro único.

Complexidade: O(n) de tempo, porque a borda direita só avança, e O(n) de
memória.
"""


def raios_palindromos(texto: str) -> list[int]:
    """Retorna o tamanho do maior palíndromo em cada um dos 2n + 1 centros.

    Os centros de índice ímpar são os caracteres; os de índice par são os
    espaços entre eles, contando as duas pontas do texto.

    >>> raios_palindromos("aba")
    [0, 1, 0, 3, 0, 1, 0]
    >>> raios_palindromos("aa")
    [0, 1, 2, 1, 0]
    """
    # None como separador nunca se confunde com um caractere do texto.
    separado: list[str | None] = [None]
    for caractere in texto:
        separado.append(caractere)
        separado.append(None)

    tamanho = len(separado)
    raios = [0] * tamanho
    centro = direita = 0  # palíndromo conhecido que chega mais à direita
    for i in range(tamanho):
        raio = 0
        if i < direita:
            raio = min(direita - i, raios[2 * centro - i])
        while (
            i - raio - 1 >= 0
            and i + raio + 1 < tamanho
            and separado[i - raio - 1] == separado[i + raio + 1]
        ):
            raio += 1
        raios[i] = raio
        if i + raio > direita:
            centro, direita = i, i + raio
    return raios


def maior_substring_palindroma(texto: str) -> str:
    """Retorna a maior substring palíndroma; em caso de empate, a primeira.

    A comparação é exata: maiúsculas, acentos e espaços contam.

    >>> maior_substring_palindroma("banana")
    'anana'
    >>> maior_substring_palindroma("carro")
    'rr'
    >>> maior_substring_palindroma("")
    ''
    """
    melhor_centro = melhor_tamanho = 0
    for centro, tamanho in enumerate(raios_palindromos(texto)):
        if tamanho > melhor_tamanho:
            melhor_centro, melhor_tamanho = centro, tamanho
    inicio = (melhor_centro - melhor_tamanho) // 2
    return texto[inicio : inicio + melhor_tamanho]


def contar_substrings_palindromas(texto: str) -> int:
    """Conta as substrings palíndromas não vazias, uma vez para cada posição.

    Um centro cujo maior palíndromo tem tamanho t contém um palíndromo menor a
    cada dois caracteres retirados, o que dá (t + 1) // 2 no total.

    >>> contar_substrings_palindromas("aaa")
    6
    >>> contar_substrings_palindromas("abc")
    3
    """
    return sum((tamanho + 1) // 2 for tamanho in raios_palindromos(texto))
