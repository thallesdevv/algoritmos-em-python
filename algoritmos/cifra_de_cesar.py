"""Cifra de César.

Cifra de substituição em que cada letra é trocada pela que está um número fixo
de posições à frente no alfabeto, voltando ao início depois do "z". Para
decifrar, basta deslocar o mesmo número de posições para trás.

Só as letras de A a Z são deslocadas, preservando maiúsculas e minúsculas.
Espaços, dígitos, pontuação e letras acentuadas ficam como estão.

Com apenas 25 deslocamentos úteis, a cifra é quebrada por força bruta: serve
para estudo, não para proteger dados.

Complexidade: O(n) de tempo e O(n) de memória, com n o tamanho do texto.
"""

TAMANHO_ALFABETO = 26


def _deslocar_letra(caractere: str, deslocamento: int) -> str:
    """Desloca uma letra de A a Z; devolve qualquer outro caractere intacto.

    >>> _deslocar_letra("z", 1)
    'a'
    >>> _deslocar_letra("!", 1)
    '!'
    """
    if "a" <= caractere <= "z":
        base = ord("a")
    elif "A" <= caractere <= "Z":
        base = ord("A")
    else:
        return caractere
    return chr(base + (ord(caractere) - base + deslocamento) % TAMANHO_ALFABETO)


def cifrar(texto: str, deslocamento: int) -> str:
    """Cifra ``texto`` avançando cada letra ``deslocamento`` posições.

    O deslocamento pode ser negativo ou maior que 26. Lança ``ValueError`` se
    ele não for um número inteiro.

    >>> cifrar("Ataque ao amanhecer!", 3)
    'Dwdtxh dr dpdqkhfhu!'
    >>> cifrar("xyz", 3)
    'abc'
    >>> cifrar("abc", -1)
    'zab'
    """
    if not isinstance(deslocamento, int) or isinstance(deslocamento, bool):
        raise ValueError("o deslocamento deve ser um número inteiro")
    return "".join(_deslocar_letra(caractere, deslocamento) for caractere in texto)


def decifrar(texto: str, deslocamento: int) -> str:
    """Recupera o texto original cifrado com o mesmo ``deslocamento``.

    Lança ``ValueError`` se o deslocamento não for um número inteiro.

    >>> decifrar("Dwdtxh dr dpdqkhfhu!", 3)
    'Ataque ao amanhecer!'
    >>> decifrar("abc", 3)
    'xyz'
    """
    if not isinstance(deslocamento, int) or isinstance(deslocamento, bool):
        raise ValueError("o deslocamento deve ser um número inteiro")
    return cifrar(texto, -deslocamento)
