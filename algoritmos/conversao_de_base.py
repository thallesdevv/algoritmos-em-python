"""Conversão entre bases numéricas.

Converte números inteiros entre quaisquer bases de 2 a 36, usando os dígitos
0-9 e as letras A-Z. A conversão passa por um inteiro intermediário:

1. Texto para inteiro (método de Horner): percorre os dígitos da esquerda para
   a direita, multiplicando o acumulado pela base e somando o novo dígito.
2. Inteiro para texto (divisões sucessivas): divide o número pela base até
   chegar a zero; os restos, lidos de trás para frente, são os dígitos.

Complexidade: O(n + m) operações aritméticas e O(n + m) de memória, em que n e
m são as quantidades de dígitos na base de origem e na de destino.
"""

DIGITOS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _validar_base(base: int) -> None:
    """Lança ``ValueError`` se ``base`` não estiver entre 2 e 36."""
    if not 2 <= base <= len(DIGITOS):
        raise ValueError("a base deve estar entre 2 e 36")


def para_inteiro(numero: str, base: int) -> int:
    """Interpreta o texto ``numero``, escrito em ``base``, como um inteiro.

    Aceita letras maiúsculas ou minúsculas e um sinal opcional no início.

    >>> para_inteiro("1010", 2)
    10
    >>> para_inteiro("-ff", 16)
    -255
    """
    _validar_base(base)
    negativo = numero.startswith("-")
    digitos = numero[1:] if numero.startswith(("-", "+")) else numero
    if not digitos:
        raise ValueError("o número deve ter pelo menos um dígito")

    total = 0
    for caractere in digitos:
        valor = DIGITOS.find(caractere.upper())
        if valor == -1 or valor >= base:
            raise ValueError(f"dígito inválido para a base {base}: {caractere!r}")
        total = total * base + valor
    return -total if negativo else total


def de_inteiro(numero: int, base: int) -> str:
    """Escreve o inteiro ``numero`` como texto em ``base``.

    >>> de_inteiro(10, 2)
    '1010'
    >>> de_inteiro(-255, 16)
    '-FF'
    """
    _validar_base(base)
    if numero == 0:
        return "0"

    restante = abs(numero)
    digitos = []
    while restante > 0:
        restante, resto = divmod(restante, base)
        digitos.append(DIGITOS[resto])
    if numero < 0:
        digitos.append("-")
    return "".join(reversed(digitos))


def converter_base(numero: str, origem: int, destino: int) -> str:
    """Converte ``numero`` da base ``origem`` para a base ``destino``.

    >>> converter_base("11111111", 2, 16)
    'FF'
    >>> converter_base("755", 8, 2)
    '111101101'
    """
    return de_inteiro(para_inteiro(numero, origem), destino)
