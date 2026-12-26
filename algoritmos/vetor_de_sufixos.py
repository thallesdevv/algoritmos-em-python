"""Vetor de sufixos.

Lista as posições iniciais de todos os sufixos de um texto, em ordem
alfabética. Como toda substring é o começo de algum sufixo, essa lista permite
procurar qualquer padrão com busca binária, sem reler o texto inteiro.

A construção usa duplicação de prefixos: os sufixos são ordenados pelo primeiro
caractere, depois pelos 2 primeiros, 4, 8 e assim por diante. Para ordenar por
2k caracteres basta comparar o par (classe dos k primeiros, classe dos k
seguintes), que já é conhecido da rodada anterior. Cada rodada usa ordenação
por contagem, que é linear.

O vetor de prefixos comuns (LCP), calculado com o algoritmo de Kasai, guarda
quantos caracteres cada sufixo compartilha com o anterior na ordem. O maior
valor dele revela a maior substring repetida.

Complexidade, para um texto de tamanho n e um padrão de tamanho m:
- construção: O(n log n) de tempo, O(n) de memória;
- vetor de prefixos comuns: O(n) de tempo e de memória;
- busca: O(m log n) de tempo, mais a ordenação das posições encontradas.
"""

from algoritmos.merge_sort import merge_sort


def _ordenar_por_contagem(
    indices: list[int], chaves: list[int], quantidade: int
) -> list[int]:
    """Ordena ``indices`` pela chave de cada um, mantendo a ordem dos empates.

    As chaves devem estar entre 0 e ``quantidade - 1``.
    """
    posicoes = [0] * (quantidade + 1)
    for indice in indices:
        posicoes[chaves[indice] + 1] += 1
    for chave in range(quantidade):
        posicoes[chave + 1] += posicoes[chave]

    ordenados = [0] * len(indices)
    for indice in indices:
        chave = chaves[indice]
        ordenados[posicoes[chave]] = indice
        posicoes[chave] += 1
    return ordenados


def vetor_de_sufixos(texto: str) -> list[int]:
    """Retorna as posições iniciais dos sufixos de ``texto`` em ordem alfabética.

    >>> vetor_de_sufixos("banana")
    [5, 3, 1, 0, 4, 2]
    >>> vetor_de_sufixos("aaa")
    [2, 1, 0]
    >>> vetor_de_sufixos("")
    []
    """
    tamanho = len(texto)
    if tamanho == 0:
        return []

    # Ordena pelo primeiro caractere, um byte do código Unicode por vez.
    codigos = [ord(caractere) for caractere in texto]
    sufixos = list(range(tamanho))
    for deslocamento in (0, 8, 16):
        byte = [(codigo >> deslocamento) & 0xFF for codigo in codigos]
        sufixos = _ordenar_por_contagem(sufixos, byte, 256)

    # Sufixos que ainda não se distinguem ficam na mesma classe.
    classes = [0] * tamanho
    for anterior, atual in zip(sufixos, sufixos[1:]):
        classes[atual] = classes[anterior] + (codigos[atual] != codigos[anterior])

    comprimento = 1
    while classes[sufixos[-1]] < tamanho - 1:
        # Ordem pela segunda metade: quem não tem segunda metade vem primeiro.
        por_segunda_metade = list(range(tamanho - comprimento, tamanho))
        for sufixo in sufixos:
            if sufixo >= comprimento:
                por_segunda_metade.append(sufixo - comprimento)

        quantidade = classes[sufixos[-1]] + 1
        sufixos = _ordenar_por_contagem(por_segunda_metade, classes, quantidade)

        def par(inicio: int) -> tuple[int, int]:
            meio = inicio + comprimento
            return classes[inicio], classes[meio] if meio < tamanho else -1

        novas_classes = [0] * tamanho
        for anterior, atual in zip(sufixos, sufixos[1:]):
            novas_classes[atual] = novas_classes[anterior] + (
                par(atual) != par(anterior)
            )
        classes = novas_classes
        comprimento *= 2
    return sufixos


def vetor_de_prefixos_comuns(texto: str, sufixos: list[int]) -> list[int]:
    """Retorna quantos caracteres cada sufixo compartilha com o anterior na ordem.

    O primeiro valor é sempre 0, pois o primeiro sufixo não tem anterior.
    Lança ``ValueError`` se ``sufixos`` não tiver cada posição do texto
    exatamente uma vez.

    >>> vetor_de_prefixos_comuns("banana", [5, 3, 1, 0, 4, 2])
    [0, 1, 3, 0, 0, 2]
    >>> vetor_de_prefixos_comuns("abc", [0, 1, 2])
    [0, 0, 0]
    """
    tamanho = len(texto)
    if len(sufixos) != tamanho or set(sufixos) != set(range(tamanho)):
        raise ValueError("o vetor de sufixos não corresponde ao texto")

    ordem = [0] * tamanho
    for posicao, sufixo in enumerate(sufixos):
        ordem[sufixo] = posicao

    comuns = [0] * tamanho
    iguais = 0
    for inicio in range(tamanho):
        if ordem[inicio] == 0:
            iguais = 0
            continue
        vizinho = sufixos[ordem[inicio] - 1]
        while (
            inicio + iguais < tamanho
            and vizinho + iguais < tamanho
            and texto[inicio + iguais] == texto[vizinho + iguais]
        ):
            iguais += 1
        comuns[ordem[inicio]] = iguais
        # Sem o primeiro caractere, o próximo sufixo perde no máximo 1 igual.
        if iguais > 0:
            iguais -= 1
    return comuns


def buscar_padrao(texto: str, padrao: str, sufixos: list[int]) -> list[int]:
    """Retorna, em ordem crescente, as posições de ``padrao`` em ``texto``.

    ``sufixos`` deve ser o resultado de ``vetor_de_sufixos(texto)`` e pode ser
    reaproveitado em várias buscas. Lança ``ValueError`` se o padrão for vazio
    ou se o tamanho de ``sufixos`` for diferente do tamanho do texto.

    >>> sufixos = vetor_de_sufixos("banana")
    >>> buscar_padrao("banana", "ana", sufixos)
    [1, 3]
    >>> buscar_padrao("banana", "nab", sufixos)
    []
    """
    if not padrao:
        raise ValueError("o padrão não pode ser vazio")
    if len(sufixos) != len(texto):
        raise ValueError("o vetor de sufixos não corresponde ao texto")

    def primeira_posicao(incluir_iguais: bool) -> int:
        """Conta os sufixos cujo começo é menor (ou igual) ao padrão."""
        inicio, fim = 0, len(sufixos)
        while inicio < fim:
            meio = (inicio + fim) // 2
            comeco = texto[sufixos[meio] : sufixos[meio] + len(padrao)]
            if comeco < padrao or (incluir_iguais and comeco == padrao):
                inicio = meio + 1
            else:
                fim = meio
        return inicio

    return merge_sort(sufixos[primeira_posicao(False) : primeira_posicao(True)])


def maior_substring_repetida(texto: str) -> str:
    """Retorna a maior substring que aparece pelo menos duas vezes em ``texto``.

    As ocorrências podem se sobrepor. Em caso de empate, retorna a primeira em
    ordem alfabética. Se nada se repetir, retorna uma string vazia.

    >>> maior_substring_repetida("banana")
    'ana'
    >>> maior_substring_repetida("abc")
    ''
    """
    sufixos = vetor_de_sufixos(texto)
    inicio, tamanho = 0, 0
    for sufixo, comum in zip(sufixos, vetor_de_prefixos_comuns(texto, sufixos)):
        if comum > tamanho:
            inicio, tamanho = sufixo, comum
    return texto[inicio : inicio + tamanho]
