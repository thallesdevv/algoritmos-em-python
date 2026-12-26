"""RSA didático.

Criptografia de chave pública: qualquer pessoa cifra com a chave pública, mas só
quem tem a chave privada decifra. A construção das chaves segue estes passos:

1. escolher dois primos distintos ``p`` e ``q`` e calcular ``n = p * q``;
2. calcular ``phi = (p - 1) * (q - 1)``;
3. escolher ``e`` sem fatores em comum com ``phi``;
4. calcular ``d``, o inverso de ``e`` módulo ``phi``.

A chave pública é ``(n, e)`` e a privada é ``(n, d)``. Cifrar é calcular
``c = m^e mod n`` e decifrar é calcular ``m = c^d mod n``. Descobrir ``d`` a
partir da chave pública é fácil para quem conhece ``p`` e ``q``, e por isso a
segurança depende da dificuldade de fatorar ``n``.

Esta versão é didática: não usa preenchimento aleatório (como o OAEP), então
mensagens iguais geram cifras iguais. Não deve proteger dados reais.

Complexidade: cifrar e decifrar fazem O(log e) e O(log d) multiplicações
modulares por bloco, com O(1) de memória por bloco. Gerar chaves de ``b`` bits
testa em média O(b) candidatos a primo, cada um com O(b) multiplicações
modulares por rodada de Miller-Rabin.
"""

import secrets

Chave = tuple[int, int]

_PRIMOS_PEQUENOS = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_RODADAS = 40
_EXPOENTE_PADRAO = 65537
_MARCADOR = 1


def eh_provavel_primo(numero: int) -> bool:
    """Testa a primalidade pelo método probabilístico de Miller-Rabin.

    Um primo sempre é aceito. Um composto passa por engano com probabilidade de
    no máximo ``4 ** -40``.

    >>> eh_provavel_primo(65537)
    True
    >>> eh_provavel_primo(561)
    False
    """
    if numero < 2:
        return False
    for primo in _PRIMOS_PEQUENOS:
        if numero % primo == 0:
            return numero == primo

    # Escreve numero - 1 como impar * 2^dobras.
    impar, dobras = numero - 1, 0
    while impar % 2 == 0:
        impar //= 2
        dobras += 1

    for _ in range(_RODADAS):
        base = secrets.randbelow(numero - 3) + 2
        x = pow(base, impar, numero)
        if x in (1, numero - 1):
            continue
        for _ in range(dobras - 1):
            x = x * x % numero
            if x == numero - 1:
                break
        else:
            return False
    return True


def inverso_modular(valor: int, modulo: int) -> int:
    """Encontra ``x`` tal que ``valor * x % modulo == 1``.

    Usa o algoritmo de Euclides estendido.

    >>> inverso_modular(17, 3120)
    2753
    >>> inverso_modular(3, 7)
    5
    """
    if modulo < 2:
        raise ValueError("o módulo deve ser maior que 1")
    resto_anterior, resto = valor % modulo, modulo
    coef_anterior, coef = 1, 0
    while resto:
        quociente = resto_anterior // resto
        resto_anterior, resto = resto, resto_anterior - quociente * resto
        coef_anterior, coef = coef, coef_anterior - quociente * coef
    if resto_anterior != 1:
        raise ValueError("o valor não tem inverso nesse módulo")
    return coef_anterior % modulo


def chaves_a_partir_de_primos(p: int, q: int, e: int) -> tuple[Chave, Chave]:
    """Monta o par ``(publica, privada)`` com os primos e o expoente dados.

    >>> chaves_a_partir_de_primos(61, 53, 17)
    ((3233, 17), (3233, 2753))
    >>> chaves_a_partir_de_primos(3, 11, 7)
    ((33, 7), (33, 3))
    """
    if p == q:
        raise ValueError("p e q devem ser diferentes")
    if not (eh_provavel_primo(p) and eh_provavel_primo(q)):
        raise ValueError("p e q devem ser primos")
    phi = (p - 1) * (q - 1)
    if not 1 < e < phi:
        raise ValueError("e deve estar entre 2 e phi - 1")
    d = inverso_modular(e, phi)
    n = p * q
    return (n, e), (n, d)


def _sortear_primo(bits: int) -> int:
    """Sorteia um primo de ``bits`` bits que serve ao expoente padrão."""
    # Os dois bits mais altos ligados garantem que n = p * q não perca um bit.
    fixos = (0b11 << (bits - 2)) | 1
    while True:
        candidato = secrets.randbits(bits) | fixos
        # Como o expoente padrão é primo, basta que ele não divida p - 1.
        if candidato % _EXPOENTE_PADRAO != 1 and eh_provavel_primo(candidato):
            return candidato


def gerar_chaves(bits: int = 1024) -> tuple[Chave, Chave]:
    """Sorteia um par ``(publica, privada)`` cujo ``n`` tem exatamente ``bits`` bits.

    >>> publica, privada = gerar_chaves(128)
    >>> publica[0].bit_length()
    128
    >>> decifrar(cifrar(42, publica), privada)
    42
    """
    if bits < 32:
        raise ValueError("a chave deve ter pelo menos 32 bits")
    p = _sortear_primo(bits // 2)
    q = _sortear_primo(bits - bits // 2)
    while p == q:
        q = _sortear_primo(bits - bits // 2)
    return chaves_a_partir_de_primos(p, q, _EXPOENTE_PADRAO)


def _aplicar_chave(valor: int, chave: Chave) -> int:
    n, expoente = chave
    if not 0 <= valor < n:
        raise ValueError("o valor deve estar entre 0 e n - 1")
    return pow(valor, expoente, n)


def cifrar(mensagem: int, publica: Chave) -> int:
    """Cifra um número entre 0 e ``n - 1`` com a chave pública.

    >>> cifrar(65, (3233, 17))
    2790
    >>> cifrar(2, (33, 7))
    29
    """
    return _aplicar_chave(mensagem, publica)


def decifrar(cifra: int, privada: Chave) -> int:
    """Recupera o número original com a chave privada.

    >>> decifrar(2790, (3233, 2753))
    65
    >>> decifrar(29, (33, 3))
    2
    """
    return _aplicar_chave(cifra, privada)


def cifrar_texto(texto: str, publica: Chave) -> list[int]:
    """Cifra um texto em UTF-8, dividido em blocos que cabem em ``n``.

    Cada bloco começa com um byte marcador, que preserva zeros à esquerda.

    >>> publica, privada = chaves_a_partir_de_primos(1009, 1013, 5)
    >>> decifrar_texto(cifrar_texto("Olá", publica), privada)
    'Olá'
    >>> cifrar_texto("", publica)
    []
    """
    tamanho = (publica[0].bit_length() - 1) // 8 - 1
    if tamanho < 1:
        raise ValueError("n deve ter pelo menos 17 bits para cifrar texto")
    dados = texto.encode("utf-8")
    return [
        cifrar(
            int.from_bytes(bytes([_MARCADOR]) + dados[i : i + tamanho], "big"),
            publica,
        )
        for i in range(0, len(dados), tamanho)
    ]


def decifrar_texto(blocos: list[int], privada: Chave) -> str:
    """Decifra os blocos produzidos por ``cifrar_texto``.

    Levanta ``ValueError`` se os blocos não formarem um texto válido, o que
    costuma indicar chave errada.

    >>> publica, privada = chaves_a_partir_de_primos(1009, 1013, 5)
    >>> decifrar_texto(cifrar_texto("RSA", publica), privada)
    'RSA'
    >>> decifrar_texto([], privada)
    ''
    """
    dados = bytearray()
    for bloco in blocos:
        valor = decifrar(bloco, privada)
        conteudo = valor.to_bytes((valor.bit_length() + 7) // 8, "big")
        if len(conteudo) < 2 or conteudo[0] != _MARCADOR:
            raise ValueError("bloco inválido ou chave errada")
        dados += conteudo[1:]
    return dados.decode("utf-8")
