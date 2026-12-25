"""CRC-32 (verificação de redundância cíclica).

Trata a mensagem como um polinômio com coeficientes 0 ou 1 e calcula o resto
da divisão dele por um polinômio gerador fixo, em que a subtração é um XOR. O
resto, de 32 bits, serve de soma de verificação: se a mensagem mudar no
caminho, o resto quase sempre muda também.

Esta é a variante usada em ZIP, PNG e Ethernet: os bits de cada byte são lidos
do menos para o mais significativo, o registrador começa com todos os bits em 1
e o resultado final é invertido. Uma tabela com o resto de cada um dos 256
bytes possíveis permite processar um byte por vez, em vez de um bit por vez.

O CRC detecta erros acidentais, mas não protege contra alterações propositais:
é fácil forjar uma mensagem com o mesmo CRC.

Complexidade: O(n) de tempo, sendo n o número de bytes, e O(1) de memória (a
tabela tem tamanho fixo).
"""

POLINOMIO = 0xEDB88320  # 0x04C11DB7 com os bits em ordem invertida
MASCARA = 0xFFFFFFFF


def gerar_tabela() -> list[int]:
    """Retorna o resto da divisão de cada byte (0 a 255) pelo polinômio gerador.

    >>> len(gerar_tabela())
    256
    >>> [hex(resto) for resto in gerar_tabela()[:3]]
    ['0x0', '0x77073096', '0xee0e612c']
    """
    tabela = []
    for byte in range(256):
        resto = byte
        for _ in range(8):
            if resto & 1:
                resto = (resto >> 1) ^ POLINOMIO
            else:
                resto >>= 1
        tabela.append(resto)
    return tabela


TABELA = gerar_tabela()


def crc32(dados: bytes, anterior: int = 0) -> int:
    """Retorna o CRC-32 de ``dados`` como inteiro sem sinal de 32 bits.

    Para calcular o CRC de uma mensagem em partes, passe em ``anterior`` o
    resultado da parte que veio antes. Lança ValueError se ``anterior`` não
    couber em 32 bits.

    >>> hex(crc32(b"123456789"))
    '0xcbf43926'
    >>> crc32(b"")
    0
    >>> crc32(b"56789", crc32(b"1234")) == crc32(b"123456789")
    True
    """
    if not 0 <= anterior <= MASCARA:
        raise ValueError("o CRC anterior deve estar entre 0 e 2**32 - 1")
    registrador = anterior ^ MASCARA
    for byte in dados:
        registrador = (registrador >> 8) ^ TABELA[(registrador ^ byte) & 0xFF]
    return registrador ^ MASCARA


def esta_integro(dados: bytes, esperado: int) -> bool:
    """Indica se o CRC-32 de ``dados`` é igual ao valor ``esperado``.

    >>> esta_integro(b"123456789", 0xCBF43926)
    True
    >>> esta_integro(b"123456780", 0xCBF43926)
    False
    """
    return crc32(dados) == esperado
