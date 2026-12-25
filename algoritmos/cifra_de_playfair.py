"""Cifra de Playfair.

Cifra pares de letras em vez de letras isoladas. A chave preenche uma grade
5x5 com o alfabeto (I e J dividem a mesma casa), e cada par é trocado de
acordo com a posição das duas letras na grade:

- mesma linha: cada letra vira a vizinha da direita;
- mesma coluna: cada letra vira a vizinha de baixo;
- caso contrário: cada letra vira a que está na sua linha e na coluna da outra.

Um par não pode ter letras iguais, então um X é inserido entre elas. O X também
completa textos de tamanho ímpar. Quando a própria letra é X, usa-se Q.

Trabalhar com pares esconde a frequência das letras isoladas, mas a frequência
dos pares ainda denuncia o texto. Tem valor histórico e didático, não oferece
segurança real.

Complexidade: O(n + k) de tempo e de memória, para um texto de tamanho n e uma
chave de tamanho k. A grade tem tamanho fixo.
"""

import unicodedata

ALFABETO = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
LADO = 5


def _normalizar(texto: str) -> str:
    """Deixa só letras de A a Z, maiúsculas, sem acentos e com J trocado por I.

    >>> _normalizar("Já é hora!")
    'IAEHORA'
    >>> _normalizar("123")
    ''
    """
    letras = []
    for caractere in unicodedata.normalize("NFD", texto).upper():
        if "A" <= caractere <= "Z":
            letras.append("I" if caractere == "J" else caractere)
        elif caractere.isalpha():
            raise ValueError(f"letra fora do alfabeto latino: {caractere!r}")
    return "".join(letras)


def montar_grade(chave: str) -> str:
    """Retorna as 25 letras da grade, lidas linha por linha.

    Primeiro vêm as letras da chave, sem repetição, depois o resto do alfabeto.

    >>> montar_grade("playfair example")
    'PLAYFIREXMBCDGHKNOQSTUVWZ'
    >>> montar_grade("abc")
    'ABCDEFGHIKLMNOPQRSTUVWXYZ'
    """
    letras_da_chave = _normalizar(chave)
    if not letras_da_chave:
        raise ValueError("a chave precisa ter pelo menos uma letra")
    return "".join(dict.fromkeys(letras_da_chave + ALFABETO))


def separar_em_pares(texto: str) -> list[str]:
    """Divide o texto em pares de letras diferentes, inserindo X (ou Q).

    >>> separar_em_pares("carro")
    ['CA', 'RX', 'RO']
    >>> separar_em_pares("sol")
    ['SO', 'LX']
    """
    letras = _normalizar(texto)
    pares = []
    i = 0
    while i < len(letras):
        primeira = letras[i]
        if i + 1 < len(letras) and letras[i + 1] != primeira:
            segunda = letras[i + 1]
            i += 2
        else:
            segunda = "Q" if primeira == "X" else "X"
            i += 1
        pares.append(primeira + segunda)
    return pares


def _trocar_pares(pares: list[str], grade: str, passo: int) -> str:
    """Aplica as regras da grade; ``passo`` é 1 para cifrar e -1 para decifrar.

    >>> _trocar_pares(["AB"], ALFABETO, 1)
    'BC'
    >>> _trocar_pares(["BC"], ALFABETO, -1)
    'AB'
    """
    posicoes = {letra: divmod(i, LADO) for i, letra in enumerate(grade)}
    resultado = []
    for primeira, segunda in pares:
        linha_1, coluna_1 = posicoes[primeira]
        linha_2, coluna_2 = posicoes[segunda]
        if linha_1 == linha_2:
            coluna_1 = (coluna_1 + passo) % LADO
            coluna_2 = (coluna_2 + passo) % LADO
        elif coluna_1 == coluna_2:
            linha_1 = (linha_1 + passo) % LADO
            linha_2 = (linha_2 + passo) % LADO
        else:
            coluna_1, coluna_2 = coluna_2, coluna_1
        resultado.append(grade[linha_1 * LADO + coluna_1])
        resultado.append(grade[linha_2 * LADO + coluna_2])
    return "".join(resultado)


def cifrar(texto: str, chave: str) -> str:
    """Cifra ``texto`` com ``chave``. Espaços, números e pontuação são descartados.

    >>> cifrar("hide the gold in the tree stump", "playfair example")
    'BMODZBXDNABEKUDMUIXMMOUVIF'
    >>> cifrar("", "chave")
    ''
    """
    return _trocar_pares(separar_em_pares(texto), montar_grade(chave), 1)


def decifrar(texto_cifrado: str, chave: str) -> str:
    """Desfaz ``cifrar``.

    As letras X e Q inseridas continuam no resultado, porque não há como
    distingui-las das letras originais. Pelo mesmo motivo, todo J volta como I.

    >>> decifrar("BMODZBXDNABEKUDMUIXMMOUVIF", "playfair example")
    'HIDETHEGOLDINTHETREXESTUMP'
    >>> decifrar(cifrar("sol", "chave"), "chave")
    'SOLX'
    """
    letras = _normalizar(texto_cifrado)
    if len(letras) % 2 != 0:
        raise ValueError("o texto cifrado precisa ter um número par de letras")
    pares = [letras[i : i + 2] for i in range(0, len(letras), 2)]
    if any(primeira == segunda for primeira, segunda in pares):
        raise ValueError("o texto cifrado não pode ter um par de letras iguais")
    return _trocar_pares(pares, montar_grade(chave), -1)
