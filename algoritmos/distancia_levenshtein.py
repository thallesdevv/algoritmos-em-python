"""Distância de Levenshtein.

Mede a diferença entre dois textos pelo menor número de edições que transforma
um no outro. Cada edição insere, remove ou substitui um único caractere.

A solução usa programação dinâmica: a distância entre dois prefixos depende
apenas das distâncias entre prefixos menores. Se os últimos caracteres são
iguais, nada é gasto com eles; se não, paga-se 1 pela melhor das três edições.
Como cada linha da tabela só depende da anterior, bastam duas linhas para obter
a distância. Já para recuperar as edições é preciso guardar a tabela inteira.

Complexidade: O(n * m) de tempo, com n e m os tamanhos dos textos. A distância
usa O(min(n, m)) de memória, e a lista de edições usa O(n * m).
"""


def distancia_levenshtein(origem: str, destino: str) -> int:
    """Retorna o menor número de edições que transforma ``origem`` em ``destino``.

    Maiúsculas, minúsculas e letras acentuadas são caracteres diferentes.

    >>> distancia_levenshtein("gato", "pato")
    1
    >>> distancia_levenshtein("kitten", "sitting")
    3
    >>> distancia_levenshtein("", "abc")
    3
    """
    # A distância é simétrica: o menor texto define o tamanho das linhas.
    if len(destino) > len(origem):
        origem, destino = destino, origem

    anterior = list(range(len(destino) + 1))
    for i, letra_origem in enumerate(origem, start=1):
        atual = [i]
        for j, letra_destino in enumerate(destino, start=1):
            custo = 0 if letra_origem == letra_destino else 1
            atual.append(
                min(
                    anterior[j] + 1,  # remove letra_origem
                    atual[j - 1] + 1,  # insere letra_destino
                    anterior[j - 1] + custo,  # mantém ou substitui
                )
            )
        anterior = atual
    return anterior[-1]


def listar_edicoes(origem: str, destino: str) -> list[tuple[str, str, str]]:
    """Retorna uma sequência mínima de edições de ``origem`` para ``destino``.

    Cada edição é uma tupla ``(operacao, antes, depois)``, na ordem do texto,
    em que ``operacao`` é "substituir", "remover" ou "inserir". Caracteres
    mantidos não aparecem. Pode haver várias sequências mínimas; só uma é dada.

    >>> listar_edicoes("gato", "patos")
    [('substituir', 'g', 'p'), ('inserir', '', 's')]
    >>> listar_edicoes("casa", "asa")
    [('remover', 'c', '')]
    >>> listar_edicoes("igual", "igual")
    []
    """
    tabela = [list(range(len(destino) + 1))]
    for i, letra_origem in enumerate(origem, start=1):
        linha = [i]
        for j, letra_destino in enumerate(destino, start=1):
            custo = 0 if letra_origem == letra_destino else 1
            linha.append(
                min(
                    tabela[i - 1][j] + 1,
                    linha[j - 1] + 1,
                    tabela[i - 1][j - 1] + custo,
                )
            )
        tabela.append(linha)

    # Volta do fim da tabela até o início, refazendo as escolhas.
    edicoes = []
    i, j = len(origem), len(destino)
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            custo = 0 if origem[i - 1] == destino[j - 1] else 1
            if tabela[i][j] == tabela[i - 1][j - 1] + custo:
                if custo:
                    edicoes.append(("substituir", origem[i - 1], destino[j - 1]))
                i, j = i - 1, j - 1
                continue
        if i > 0 and tabela[i][j] == tabela[i - 1][j] + 1:
            edicoes.append(("remover", origem[i - 1], ""))
            i -= 1
        else:
            edicoes.append(("inserir", "", destino[j - 1]))
            j -= 1
    edicoes.reverse()
    return edicoes
