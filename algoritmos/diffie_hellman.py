"""Troca de chaves Diffie-Hellman.

Permite que duas pessoas combinem um segredo conversando por um canal público.
As duas concordam com um primo ``p`` e um gerador ``g``. Cada uma sorteia um
expoente privado ``a`` e publica ``g^a mod p``. Elevando a chave pública da
outra pessoa ao próprio expoente, ambas chegam ao mesmo valor:

    (g^b)^a = (g^a)^b = g^(ab)  (mod p)

Quem só observa o canal vê ``p``, ``g``, ``g^a`` e ``g^b``, e para achar o
segredo precisaria resolver o logaritmo discreto, inviável para primos grandes
bem escolhidos.

Esta versão é didática: não autentica as partes (um intermediário pode se passar
por cada uma delas) e não deve proteger dados reais.

Complexidade: O(log e) multiplicações modulares para um expoente ``e``, com O(1)
de memória. Verificar um gerador custa O(raiz de p) de tempo, por fatorar
``p - 1`` com divisões sucessivas, e serve apenas para primos pequenos.
"""

import secrets


def potencia_modular(base: int, expoente: int, modulo: int) -> int:
    """Calcula ``base ** expoente % modulo`` por quadrados sucessivos.

    >>> potencia_modular(5, 6, 23)
    8
    >>> potencia_modular(2, 0, 7)
    1
    """
    if modulo < 1:
        raise ValueError("o módulo deve ser positivo")
    if expoente < 0:
        raise ValueError("o expoente não pode ser negativo")
    resultado = 1 % modulo
    base %= modulo
    while expoente > 0:
        if expoente & 1:
            resultado = resultado * base % modulo
        base = base * base % modulo
        expoente >>= 1
    return resultado


def _fatores_primos(numero: int) -> set[int]:
    """Retorna os fatores primos distintos de ``numero``."""
    fatores = set()
    divisor = 2
    while divisor * divisor <= numero:
        while numero % divisor == 0:
            fatores.add(divisor)
            numero //= divisor
        divisor += 1
    if numero > 1:
        fatores.add(numero)
    return fatores


def eh_gerador(g: int, p: int) -> bool:
    """Diz se as potências de ``g`` percorrem todos os valores de 1 a ``p - 1``.

    Isso ocorre quando ``g^((p-1)/q)`` é diferente de 1 para todo fator primo
    ``q`` de ``p - 1``.

    >>> eh_gerador(5, 23)
    True
    >>> eh_gerador(2, 23)
    False
    """
    if p < 2 or _fatores_primos(p) != {p}:
        raise ValueError("p deve ser primo")
    if g % p == 0:
        return False
    return all(
        potencia_modular(g, (p - 1) // fator, p) != 1
        for fator in _fatores_primos(p - 1)
    )


def _validar_parametros(p: int, g: int) -> None:
    """Confere os limites de ``p`` e ``g``, sem testar se ``p`` é primo."""
    if p < 5 or p % 2 == 0:
        raise ValueError("p deve ser um primo maior ou igual a 5")
    if not 2 <= g <= p - 2:
        raise ValueError("g deve estar entre 2 e p - 2")


def _validar_chave_privada(privada: int, p: int) -> None:
    if not 1 <= privada <= p - 2:
        raise ValueError("a chave privada deve estar entre 1 e p - 2")


def chave_publica(privada: int, p: int, g: int) -> int:
    """Calcula a chave pública ``g^privada mod p``.

    >>> chave_publica(6, 23, 5)
    8
    >>> chave_publica(15, 23, 5)
    19
    """
    _validar_parametros(p, g)
    _validar_chave_privada(privada, p)
    return potencia_modular(g, privada, p)


def gerar_par_de_chaves(p: int, g: int) -> tuple[int, int]:
    """Sorteia uma chave privada e retorna o par ``(privada, publica)``.

    Repete o sorteio se a chave pública for 1 ou ``p - 1``, valores que
    deixariam o segredo previsível.

    >>> privada, publica = gerar_par_de_chaves(23, 5)
    >>> publica == chave_publica(privada, 23, 5)
    True
    >>> 2 <= publica <= 21
    True
    """
    _validar_parametros(p, g)
    while True:
        privada = secrets.randbelow(p - 2) + 1
        publica = chave_publica(privada, p, g)
        if 2 <= publica <= p - 2:
            return privada, publica


def segredo_compartilhado(publica_do_outro: int, privada: int, p: int) -> int:
    """Combina a chave pública recebida com a própria chave privada.

    Rejeita as chaves públicas 0, 1 e ``p - 1``, que forçariam um segredo
    previsível.

    >>> segredo_compartilhado(19, 6, 23)
    2
    >>> segredo_compartilhado(8, 15, 23)
    2
    """
    if p < 5 or p % 2 == 0:
        raise ValueError("p deve ser um primo maior ou igual a 5")
    _validar_chave_privada(privada, p)
    if not 2 <= publica_do_outro <= p - 2:
        raise ValueError("a chave pública deve estar entre 2 e p - 2")
    return potencia_modular(publica_do_outro, privada, p)
