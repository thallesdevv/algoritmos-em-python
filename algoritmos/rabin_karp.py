"""Busca de padrão Rabin-Karp.

Compara o hash do padrão com o hash de cada janela do texto de mesmo tamanho.
O hash trata os caracteres como dígitos de um número numa base fixa, módulo um
primo. Assim, ao deslizar a janela, basta retirar o dígito que sai e acrescentar
o que entra, sem reler o trecho inteiro. Textos diferentes podem ter o mesmo
hash (colisão), por isso os caracteres são conferidos quando os hashes coincidem.

Complexidade: O(n + m) de tempo esperado quando há poucas ocorrências e
colisões, e O(n * m) no pior caso, com n o tamanho do texto e m o tamanho do
padrão. Usa O(1) de memória, além da lista de resultados.
"""

BASE = 256
MODULO = 2**61 - 1


def calcular_hash(texto: str, modulo: int = MODULO) -> int:
    """Calcula o hash polinomial de ``texto``, módulo ``modulo``.

    >>> calcular_hash("ab")  # 97 * 256 + 98
    24930
    >>> calcular_hash("ab", modulo=101)
    84
    >>> calcular_hash("")
    0
    """
    if modulo < 1:
        raise ValueError("o módulo deve ser positivo")
    valor = 0
    for caractere in texto:
        valor = (valor * BASE + ord(caractere)) % modulo
    return valor


def buscar_padrao(texto: str, padrao: str, modulo: int = MODULO) -> list[int]:
    """Retorna os índices em que ``padrao`` começa em ``texto``, em ordem.

    Ocorrências sobrepostas também são incluídas. O ``modulo`` afeta só a
    quantidade de colisões, nunca o resultado. Lança ``ValueError`` se o padrão
    for vazio ou se o módulo não for positivo.

    >>> buscar_padrao("abracadabra", "abra")
    [0, 7]
    >>> buscar_padrao("aaaa", "aa")
    [0, 1, 2]
    >>> buscar_padrao("banana", "x")
    []
    """
    if not padrao:
        raise ValueError("o padrão não pode ser vazio")
    if modulo < 1:
        raise ValueError("o módulo deve ser positivo")
    tamanho = len(padrao)
    if tamanho > len(texto):
        return []

    hash_padrao = calcular_hash(padrao, modulo)
    hash_janela = calcular_hash(texto[:tamanho], modulo)
    peso_do_primeiro = pow(BASE, tamanho - 1, modulo)
    ocorrencias = []
    for inicio in range(len(texto) - tamanho + 1):
        if hash_janela == hash_padrao and texto.startswith(padrao, inicio):
            ocorrencias.append(inicio)
        fim = inicio + tamanho
        if fim < len(texto):
            hash_janela -= ord(texto[inicio]) * peso_do_primeiro
            hash_janela = (hash_janela * BASE + ord(texto[fim])) % modulo
    return ocorrencias
