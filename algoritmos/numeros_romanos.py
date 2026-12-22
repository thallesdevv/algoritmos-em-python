"""Conversão de/para números romanos.

Para escrever um inteiro em romanos, percorre os símbolos do maior para o
menor (incluindo os pares subtrativos, como IV e CM) e usa cada um enquanto
ele couber no que resta. Para ler, soma o valor de cada letra, subtraindo-o
quando a letra seguinte vale mais: em IX, o I vale -1.

Só a forma canônica é aceita, entre 1 e 3999: IIII e IC são inválidos.

Complexidade: O(n) de tempo e de memória, sendo n a quantidade de letras do
numeral. Como um numeral canônico tem no máximo 15 letras, na prática o custo
é constante para entradas válidas.
"""

MENOR_VALOR = 1
MAIOR_VALOR = 3999

SIMBOLOS = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

VALORES = {simbolo: valor for valor, simbolo in SIMBOLOS if len(simbolo) == 1}


def inteiro_para_romano(numero: int) -> str:
    """Retorna ``numero`` escrito em algarismos romanos.

    Lança ValueError se ``numero`` não for um inteiro entre 1 e 3999.

    >>> inteiro_para_romano(1994)
    'MCMXCIV'
    >>> inteiro_para_romano(8)
    'VIII'
    """
    if not isinstance(numero, int) or isinstance(numero, bool):
        raise ValueError("o número deve ser inteiro")
    if not MENOR_VALOR <= numero <= MAIOR_VALOR:
        raise ValueError(f"o número deve estar entre {MENOR_VALOR} e {MAIOR_VALOR}")

    partes = []
    restante = numero
    for valor, simbolo in SIMBOLOS:
        quantidade, restante = divmod(restante, valor)
        partes.append(simbolo * quantidade)
    return "".join(partes)


def romano_para_inteiro(romano: str) -> int:
    """Retorna o inteiro representado por ``romano``, sem diferenciar maiúsculas.

    Lança ValueError se ``romano`` não for um numeral na forma canônica.

    >>> romano_para_inteiro("MCMXCIV")
    1994
    >>> romano_para_inteiro("xlii")
    42
    >>> romano_para_inteiro("IIII")
    Traceback (most recent call last):
        ...
    ValueError: numeral romano inválido: 'IIII'
    """
    letras = romano.upper()
    total = 0
    valor_seguinte = 0
    for letra in reversed(letras):
        if letra not in VALORES:
            raise ValueError(f"numeral romano inválido: {romano!r}")
        valor = VALORES[letra]
        if valor < valor_seguinte:
            total -= valor
        else:
            total += valor
        valor_seguinte = valor

    # A soma sozinha aceitaria formas como IIII ou IC; reescrever o total
    # garante que só a grafia canônica passe.
    fora_do_intervalo = not MENOR_VALOR <= total <= MAIOR_VALOR
    if fora_do_intervalo or inteiro_para_romano(total) != letras:
        raise ValueError(f"numeral romano inválido: {romano!r}")
    return total
