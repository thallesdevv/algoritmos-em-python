"""Cifra de Vigenère.

Cifra de substituição polialfabética: cada letra do texto é deslocada como na
cifra de César, mas o deslocamento muda a cada letra e é dado por uma chave
repetida ao longo do texto. A letra "a" da chave desloca 0 posições, "b"
desloca 1, e assim por diante até "z", que desloca 25.

Como a mesma letra pode ser cifrada de várias formas, a contagem simples de
frequências, que quebra a cifra de César, deixa de funcionar.

Só as letras de A a Z são cifradas, preservando maiúsculas e minúsculas. Os
outros caracteres ficam como estão e não consomem letras da chave.

A repetição da chave permite descobrir o tamanho dela e quebrar a cifra (método
de Kasiski): serve para estudo, não para proteger dados.

Complexidade: O(n + k) de tempo e de memória, com n o tamanho do texto e k o da
chave.
"""

TAMANHO_ALFABETO = 26


def _deslocamentos_da_chave(chave: str) -> list[int]:
    """Converte cada letra da chave no deslocamento que ela representa.

    >>> _deslocamentos_da_chave("abZ")
    [0, 1, 25]
    >>> _deslocamentos_da_chave("a1")
    Traceback (most recent call last):
        ...
    ValueError: a chave deve ter só letras de A a Z, sem acentos
    """
    if not chave:
        raise ValueError("a chave não pode ser vazia")
    if not (chave.isascii() and chave.isalpha()):
        raise ValueError("a chave deve ter só letras de A a Z, sem acentos")
    return [ord(letra) - ord("a") for letra in chave.lower()]


def _aplicar(texto: str, deslocamentos: list[int]) -> str:
    """Desloca as letras do texto, repetindo ``deslocamentos`` em ciclo.

    >>> _aplicar("aa aa", [1, 2])
    'bc bc'
    >>> _aplicar("Abc", [-1])
    'Zab'
    """
    resultado = []
    posicao = 0
    for caractere in texto:
        if "a" <= caractere <= "z":
            base = ord("a")
        elif "A" <= caractere <= "Z":
            base = ord("A")
        else:
            resultado.append(caractere)
            continue
        deslocamento = deslocamentos[posicao % len(deslocamentos)]
        indice = (ord(caractere) - base + deslocamento) % TAMANHO_ALFABETO
        resultado.append(chr(base + indice))
        posicao += 1
    return "".join(resultado)


def cifrar(texto: str, chave: str) -> str:
    """Cifra ``texto`` com a ``chave``, que não diferencia maiúsculas.

    Lança ``ValueError`` se a chave for vazia ou tiver algo além de letras de
    A a Z.

    >>> cifrar("ATTACKATDAWN", "LEMON")
    'LXFOPVEFRNHR'
    >>> cifrar("Oi, mundo!", "b")
    'Pj, nvoep!'
    """
    return _aplicar(texto, _deslocamentos_da_chave(chave))


def decifrar(texto: str, chave: str) -> str:
    """Recupera o texto original cifrado com a mesma ``chave``.

    Lança ``ValueError`` nos mesmos casos de :func:`cifrar`.

    >>> decifrar("LXFOPVEFRNHR", "LEMON")
    'ATTACKATDAWN'
    >>> decifrar("Pj, nvoep!", "b")
    'Oi, mundo!'
    """
    return _aplicar(texto, [-d for d in _deslocamentos_da_chave(chave)])
