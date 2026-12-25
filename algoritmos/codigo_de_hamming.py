"""Código de Hamming.

Acrescenta bits de paridade a uma mensagem binária para que o receptor consiga
localizar e corrigir um bit trocado na transmissão.

As posições são contadas a partir de 1. As que são potências de 2 (1, 2, 4,
8...) guardam paridade e as demais guardam os dados. O bit de paridade da
posição p cobre todas as posições cujo índice, em binário, tem o bit p ligado.
Por isso, o XOR dos índices de todos os bits 1 (a síndrome) vale 0 numa palavra
íntegra e, se houver um único erro, vale exatamente a posição do bit trocado.

O código corrige um erro por palavra. Com dois ou mais erros, a correção pode
produzir uma mensagem errada sem que isso seja percebido.

Complexidade: O(n) de tempo e O(n) de memória, em que n é o tamanho da palavra
codificada. São necessários cerca de log2(n) bits de paridade.
"""


def _validar_bits(bits: str) -> None:
    """Levanta ``ValueError`` se ``bits`` for vazia ou tiver algo além de 0 e 1.

    >>> _validar_bits("0101")
    >>> _validar_bits("012")
    Traceback (most recent call last):
        ...
    ValueError: a sequência deve conter apenas 0 e 1
    """
    if not bits:
        raise ValueError("a sequência de bits não pode ser vazia")
    if any(bit not in "01" for bit in bits):
        raise ValueError("a sequência deve conter apenas 0 e 1")


def _eh_potencia_de_dois(numero: int) -> bool:
    """Indica se ``numero`` (positivo) é uma potência de 2.

    >>> _eh_potencia_de_dois(8)
    True
    >>> _eh_potencia_de_dois(6)
    False
    """
    return numero & (numero - 1) == 0


def _calcular_sindrome(palavra: str) -> int:
    """Retorna o XOR das posições (a partir de 1) que contêm o bit 1.

    >>> _calcular_sindrome("0110011")
    0
    >>> _calcular_sindrome("0110111")
    5
    """
    sindrome = 0
    for posicao, bit in enumerate(palavra, start=1):
        if bit == "1":
            sindrome ^= posicao
    return sindrome


def codificar(dados: str) -> str:
    """Retorna ``dados`` com os bits de paridade de Hamming intercalados.

    >>> codificar("1011")
    '0110011'
    >>> codificar("1")
    '111'
    """
    _validar_bits(dados)
    palavra: list[str] = []
    indice_dado = 0
    while indice_dado < len(dados):
        if _eh_potencia_de_dois(len(palavra) + 1):
            palavra.append("0")
        else:
            palavra.append(dados[indice_dado])
            indice_dado += 1

    # Cada bit ligado na síndrome indica uma paridade que precisa valer 1.
    sindrome = _calcular_sindrome("".join(palavra))
    paridade = 1
    while paridade <= len(palavra):
        if sindrome & paridade:
            palavra[paridade - 1] = "1"
        paridade *= 2
    return "".join(palavra)


def localizar_erro(palavra: str) -> int:
    """Retorna a posição (a partir de 1) do bit trocado, ou 0 se não houver erro.

    Levanta ``ValueError`` se o tamanho não for o de uma palavra de Hamming ou
    se a síndrome apontar para fora da palavra, sinal de mais de um erro.

    >>> localizar_erro("0110011")
    0
    >>> localizar_erro("0110111")
    5
    """
    _validar_bits(palavra)
    # Uma palavra nunca termina num bit de paridade: ele não cobriria nada.
    if _eh_potencia_de_dois(len(palavra)):
        raise ValueError("tamanho inválido para uma palavra de Hamming")
    sindrome = _calcular_sindrome(palavra)
    if sindrome > len(palavra):
        raise ValueError("a palavra tem mais de um erro e não pode ser corrigida")
    return sindrome


def decodificar(palavra: str) -> str:
    """Corrige até um bit trocado em ``palavra`` e retorna os dados originais.

    >>> decodificar("0110011")
    '1011'
    >>> decodificar("0110111")
    '1011'
    """
    posicao_erro = localizar_erro(palavra)
    bits = list(palavra)
    if posicao_erro:
        bits[posicao_erro - 1] = "0" if bits[posicao_erro - 1] == "1" else "1"
    return "".join(
        bit
        for posicao, bit in enumerate(bits, start=1)
        if not _eh_potencia_de_dois(posicao)
    )
