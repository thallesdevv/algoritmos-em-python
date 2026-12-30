"""Partições de um inteiro.

Uma partição de n é uma forma de escrever n como soma de inteiros positivos,
sem considerar a ordem das parcelas. O 4, por exemplo, tem cinco partições:
4, 3+1, 2+2, 2+1+1 e 1+1+1+1.

Para listar, cada partição é mantida em ordem não crescente e a próxima é
obtida da atual: retiram-se os 1s do final, diminui-se em 1 a última parcela
que sobrou e redistribui-se o que foi retirado em parcelas do maior tamanho
permitido.

Para apenas contar, usa-se programação dinâmica: as parcelas 1, 2, ..., n são
liberadas uma a uma e, para cada total, somam-se as partições que usam a
parcela recém-liberada.

Complexidade: listar custa O(n * p(n)) de tempo, em que p(n) é o número de
partições, e O(n) de memória além do resultado; contar custa O(n^2) de tempo
e O(n) de memória.
"""

from collections.abc import Iterator


def _validar(n: int) -> None:
    if not isinstance(n, int) or isinstance(n, bool):
        raise ValueError("n deve ser um número inteiro")
    if n < 0:
        raise ValueError("n não pode ser negativo")


def gerar_particoes(n: int) -> Iterator[list[int]]:
    """Gera as partições de ``n`` em ordem lexicográfica decrescente.

    Cada partição é uma lista em ordem não crescente. O zero tem uma única
    partição, a vazia.

    >>> list(gerar_particoes(4))
    [[4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]]
    >>> list(gerar_particoes(0))
    [[]]
    """
    # A validação fica fora do gerador para o erro surgir já na chamada.
    _validar(n)
    return _gerar(n)


def _gerar(n: int) -> Iterator[list[int]]:
    partes = [n] if n > 0 else []
    while True:
        yield partes.copy()

        resto = 0
        while partes and partes[-1] == 1:
            partes.pop()
            resto += 1
        if not partes:
            return

        partes[-1] -= 1
        resto += 1
        maior_parcela = partes[-1]
        while resto > 0:
            parcela = min(resto, maior_parcela)
            partes.append(parcela)
            resto -= parcela


def contar_particoes(n: int) -> int:
    """Retorna quantas partições ``n`` tem, sem listá-las.

    >>> contar_particoes(4)
    5
    >>> contar_particoes(100)
    190569292
    """
    _validar(n)
    formas = [1] + [0] * n
    for parcela in range(1, n + 1):
        for total in range(parcela, n + 1):
            formas[total] += formas[total - parcela]
    return formas[n]
