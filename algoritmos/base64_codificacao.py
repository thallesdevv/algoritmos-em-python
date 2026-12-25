"""Codificação Base64.

Representa dados binários usando apenas 64 caracteres ASCII. Cada grupo de
3 bytes (24 bits) é dividido em 4 blocos de 6 bits, e cada bloco vira um
caractere do alfabeto. Quando o último grupo tem menos de 3 bytes, ele é
completado com zeros e a saída recebe um ou dois sinais de ``=``.

Base64 não é criptografia: qualquer pessoa consegue decodificar o texto.

Complexidade: O(n) de tempo e O(n) de memória, tanto para codificar quanto
para decodificar. A saída codificada é cerca de um terço maior que a entrada.
"""

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
VALORES = {caractere: valor for valor, caractere in enumerate(ALFABETO)}


def codificar_base64(dados: bytes) -> str:
    """Codifica ``dados`` em Base64, com preenchimento.

    >>> codificar_base64(b"Python")
    'UHl0aG9u'
    >>> codificar_base64(b"oi")
    'b2k='
    >>> codificar_base64(b"")
    ''
    """
    partes = []
    for inicio in range(0, len(dados), 3):
        grupo = dados[inicio : inicio + 3]
        faltando = 3 - len(grupo)
        bloco = int.from_bytes(grupo, "big") << (8 * faltando)
        caracteres = [ALFABETO[(bloco >> desloc) & 0b111111] for desloc in (18, 12, 6, 0)]
        partes.append("".join(caracteres[: 4 - faltando]) + "=" * faltando)
    return "".join(partes)


def decodificar_base64(texto: str) -> bytes:
    """Decodifica ``texto`` em Base64 e retorna os bytes originais.

    Lança ``ValueError`` se o tamanho não for múltiplo de 4, se houver
    caracteres fora do alfabeto, se o preenchimento estiver no lugar errado
    ou se os bits descartados do último grupo não forem zero.

    >>> decodificar_base64("UHl0aG9u")
    b'Python'
    >>> decodificar_base64("b2k=")
    b'oi'
    >>> decodificar_base64("abc")
    Traceback (most recent call last):
        ...
    ValueError: o tamanho do texto deve ser múltiplo de 4
    """
    if len(texto) % 4 != 0:
        raise ValueError("o tamanho do texto deve ser múltiplo de 4")

    preenchimento = 0
    if texto.endswith("=="):
        preenchimento = 2
    elif texto.endswith("="):
        preenchimento = 1
    conteudo = texto[: len(texto) - preenchimento]

    resultado = bytearray()
    for inicio in range(0, len(conteudo), 4):
        grupo = conteudo[inicio : inicio + 4]
        bloco = 0
        for caractere in grupo:
            if caractere not in VALORES:
                raise ValueError(f"caractere inválido em Base64: {caractere!r}")
            bloco = (bloco << 6) | VALORES[caractere]

        # Um grupo incompleto carrega 2 ou 4 bits que não formam um byte.
        bits_sobrando = 6 * len(grupo) % 8
        if bloco & ((1 << bits_sobrando) - 1):
            raise ValueError("os bits finais do último grupo devem ser zero")
        resultado += (bloco >> bits_sobrando).to_bytes(6 * len(grupo) // 8, "big")
    return bytes(resultado)
