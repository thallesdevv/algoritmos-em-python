"""Raiz quadrada modular (Tonelli-Shanks).

Dado um primo ``p``, encontra os valores ``x`` tais que x² ≡ n (mod p).

O critério de Euler diz se há solução: n^((p-1)/2) vale 1 quando ``n`` é um
quadrado módulo ``p`` e -1 quando não é. Havendo solução, escrevemos
p - 1 = q * 2^s, com ``q`` ímpar, e partimos do palpite r = n^((q+1)/2). Ele
satisfaz r² = n * t, com t = n^q. A cada passo, ``r`` é multiplicado por uma
potência de um número que não é quadrado, escolhida para diminuir a ordem de
``t``. Quando ``t`` chega a 1, ``r`` é a raiz procurada, e a outra é p - r.

Complexidade: O(log p + s²) multiplicações modulares, além da busca por um
número que não é quadrado (em média, 2 tentativas), e O(1) de memória.
"""

_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def eh_primo(n: int) -> bool:
    """Testa se ``n`` é primo com Miller-Rabin em bases fixas.

    O resultado é exato para n < 3,3 * 10^24; acima disso, é muito provável.

    >>> eh_primo(97)
    True
    >>> eh_primo(561)
    False
    """
    if n < 2:
        return False
    for base in _BASES:
        if n % base == 0:
            return n == base
    impar, expoente = n - 1, 0
    while impar % 2 == 0:
        impar //= 2
        expoente += 1
    for base in _BASES:
        x = pow(base, impar, n)
        if x in (1, n - 1):
            continue
        for _ in range(expoente - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def eh_residuo_quadratico(n: int, p: int) -> bool:
    """Diz se ``n`` é um quadrado módulo o primo ``p`` (critério de Euler).

    O zero é considerado um quadrado, pois 0² = 0.

    >>> eh_residuo_quadratico(10, 13)
    True
    >>> eh_residuo_quadratico(5, 13)
    False
    """
    if not eh_primo(p):
        raise ValueError("o módulo deve ser um número primo")
    return p == 2 or n % p == 0 or pow(n, (p - 1) // 2, p) == 1


def raizes_quadradas_modulares(n: int, p: int) -> list[int]:
    """Retorna, em ordem crescente, todo ``x`` em [0, p) com x² ≡ n (mod p).

    A lista tem duas raízes, uma só (se n ≡ 0 ou p = 2) ou nenhuma. Lança
    ``ValueError`` se ``p`` não for primo.

    >>> raizes_quadradas_modulares(10, 13)
    [6, 7]
    >>> raizes_quadradas_modulares(5, 13)
    []
    >>> raizes_quadradas_modulares(0, 7)
    [0]
    """
    if not eh_residuo_quadratico(n, p):
        return []
    n %= p
    if n == 0 or p == 2:
        return [n]

    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1

    nao_quadrado = 2
    while pow(nao_quadrado, (p - 1) // 2, p) != p - 1:
        nao_quadrado += 1

    # Invariantes: raiz² = n * t, e a ordem de t divide 2^(m - 1).
    m = s
    c = pow(nao_quadrado, q, p)
    t = pow(n, q, p)
    raiz = pow(n, (q + 1) // 2, p)
    while t != 1:
        # Menor i tal que t^(2^i) = 1.
        i, potencia = 0, t
        while potencia != 1:
            potencia = potencia * potencia % p
            i += 1
        fator = pow(c, 1 << (m - i - 1), p)
        m = i
        c = fator * fator % p
        t = t * c % p
        raiz = raiz * fator % p

    return sorted((raiz, p - raiz))
