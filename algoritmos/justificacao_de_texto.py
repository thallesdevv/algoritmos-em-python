"""Justificação de texto.

Distribui as palavras de um texto em linhas de mesma largura, alinhadas nas
duas margens. O trabalho tem duas etapas:

1. Escolher as quebras de linha. Encher cada linha ao máximo (método guloso)
   pode deixar uma linha seguinte quase vazia. Aqui, a programação dinâmica
   minimiza a soma dos quadrados das sobras de cada linha, o que espalha os
   espaços por todo o parágrafo. É a mesma ideia, simplificada, do algoritmo de
   Knuth e Plass usado no TeX. A última linha não conta no custo.
2. Preencher as linhas. A sobra é dividida igualmente entre os intervalos, e os
   espaços que não dividem de forma exata ficam nos intervalos da esquerda. A
   última linha e as linhas de uma só palavra ficam alinhadas à esquerda.

Complexidade: O(n * k) de tempo e O(n) de memória além do texto, em que n é o
número de palavras e k é o máximo de palavras que cabem em uma linha.
"""


def quebrar_linhas(palavras: list[str], largura: int) -> list[list[str]]:
    """Agrupa ``palavras`` em linhas com a menor soma de sobras ao quadrado.

    Lança ``ValueError`` se a largura não for positiva ou se alguma palavra não
    couber em uma linha.

    >>> quebrar_linhas(["aaa", "bb", "cc", "ddddd"], 6)
    [['aaa'], ['bb', 'cc'], ['ddddd']]
    >>> quebrar_linhas([], 10)
    []
    """
    if largura <= 0:
        raise ValueError("a largura deve ser positiva")
    for palavra in palavras:
        if len(palavra) > largura:
            raise ValueError(f"a palavra {palavra!r} não cabe na largura {largura}")

    total = len(palavras)
    # custos[i] é o menor custo para dispor palavras[i:]; fins[i] é onde
    # termina (sem incluir) a primeira linha dessa solução.
    custos = [0] * (total + 1)
    fins = [total] * (total + 1)
    for inicio in range(total - 1, -1, -1):
        melhor = None
        ocupado = -1  # a primeira palavra não tem espaço antes dela
        for fim in range(inicio + 1, total + 1):
            ocupado += 1 + len(palavras[fim - 1])
            if ocupado > largura:
                break
            sobra = 0 if fim == total else largura - ocupado
            custo = sobra**2 + custos[fim]
            # No empate, prefere a linha mais cheia.
            if melhor is None or custo <= melhor:
                melhor = custo
                fins[inicio] = fim
        custos[inicio] = melhor

    linhas = []
    inicio = 0
    while inicio < total:
        linhas.append(palavras[inicio : fins[inicio]])
        inicio = fins[inicio]
    return linhas


def preencher_linha(palavras: list[str], largura: int) -> str:
    """Une ``palavras`` com espaços até a linha ocupar exatamente ``largura``.

    Lança ``ValueError`` se as palavras não couberem na linha.

    >>> preencher_linha(["a", "b", "c"], 8)
    'a   b  c'
    >>> preencher_linha(["sol"], 5)
    'sol  '
    """
    intervalos = len(palavras) - 1
    espacos = largura - sum(len(palavra) for palavra in palavras)
    if espacos < max(intervalos, 0):
        raise ValueError("as palavras não cabem na largura")
    if intervalos < 1:
        return "".join(palavras) + " " * espacos

    base, extras = divmod(espacos, intervalos)
    partes = []
    for indice, palavra in enumerate(palavras[:-1]):
        partes.append(palavra)
        partes.append(" " * (base + (1 if indice < extras else 0)))
    partes.append(palavras[-1])
    return "".join(partes)


def justificar(texto: str, largura: int) -> list[str]:
    """Retorna as linhas de ``texto`` justificadas, todas com ``largura`` caracteres.

    Espaços repetidos e quebras de linha do original são ignorados.

    >>> justificar("o rato roeu a roupa do rei", 11)
    ['o rato roeu', 'a  roupa do', 'rei        ']
    >>> justificar("", 10)
    []
    """
    linhas = quebrar_linhas(texto.split(), largura)
    if not linhas:
        return []
    justificadas = [preencher_linha(linha, largura) for linha in linhas[:-1]]
    justificadas.append(" ".join(linhas[-1]).ljust(largura))
    return justificadas
