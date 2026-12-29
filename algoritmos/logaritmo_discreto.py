"""Logaritmo discreto (baby-step giant-step).

Dados a, b e m, encontra o menor x >= 0 tal que a^x = b (mod m). Calcular a
potência é rápido, mas desfazê-la é difícil: essa assimetria é a base do
Diffie-Hellman e de outros sistemas de criptografia.

A ideia é escrever x = i * n - j, com n um pouco maior que a raiz de m. A
equação vira a^(i * n) = b * a^j. Os "passos de bebê" guardam b * a^j numa
tabela para todo j < n, e os "passos de gigante" avançam de n em n no expoente
até cair num valor da tabela.

A equivalência entre as duas equações exige que a e m sejam coprimos. Quando
não são, os fatores comuns são retirados antes, um expoente de cada vez.

Complexidade: O(raiz(m)) operações modulares e O(raiz(m)) de memória, contra
O(m) de tempo da busca direta.
"""

from math import gcd, isqrt


def logaritmo_discreto(base: int, alvo: int, modulo: int) -> int | None:
    """Retorna o menor ``x >= 0`` com ``base ** x`` congruente a ``alvo``.

    Retorna ``None`` se não houver solução. O módulo não precisa ser primo nem
    coprimo com a base.

    >>> logaritmo_discreto(2, 9, 11)
    6
    >>> logaritmo_discreto(2, 3, 7) is None
    True
    >>> logaritmo_discreto(6, 8, 28)
    2
    """
    if modulo <= 0:
        raise ValueError("o módulo deve ser positivo")
    base %= modulo
    alvo %= modulo

    # Mantém a equação fator * base^(x - retirados) = alvo (mod modulo),
    # dividindo tudo pelo divisor comum até base e módulo serem coprimos.
    fator = 1 % modulo
    retirados = 0
    while (divisor := gcd(base, modulo)) > 1:
        if fator == alvo:
            return retirados
        if alvo % divisor:
            return None
        alvo //= divisor
        modulo //= divisor
        fator = fator * (base // divisor) % modulo
        retirados += 1
    if fator == alvo:
        return retirados

    n = isqrt(modulo) + 1
    # Em valores repetidos fica o maior j, que corresponde ao menor expoente.
    passos_de_bebe = {}
    valor = alvo
    for j in range(n):
        passos_de_bebe[valor] = j
        valor = valor * base % modulo

    salto = pow(base, n, modulo)
    valor = fator
    for i in range(1, n + 1):
        valor = valor * salto % modulo
        if valor in passos_de_bebe:
            return retirados + i * n - passos_de_bebe[valor]
    return None
