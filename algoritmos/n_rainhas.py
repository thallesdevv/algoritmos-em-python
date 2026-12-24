"""N rainhas.

Posiciona n rainhas num tabuleiro n x n sem que nenhuma ataque outra, ou seja,
sem duas na mesma linha, coluna ou diagonal. Usa backtracking: coloca uma
rainha por linha e, quando nenhuma coluna da linha atual serve, volta e muda a
escolha anterior. Conjuntos com as colunas e diagonais ocupadas permitem testar
cada casa em O(1): casas na mesma diagonal têm ``linha - coluna`` igual e casas
na mesma antidiagonal têm ``linha + coluna`` igual.

Cada solução é uma lista em que a posição i guarda a coluna da rainha da linha i.

Complexidade: O(n!) de tempo no pior caso, O(n) de memória além das soluções.
"""

from collections.abc import Iterator


def gerar_solucoes(n: int) -> Iterator[list[int]]:
    """Gera todas as soluções para ``n`` rainhas, em ordem lexicográfica.

    >>> list(gerar_solucoes(4))
    [[1, 3, 0, 2], [2, 0, 3, 1]]
    >>> list(gerar_solucoes(3))
    []
    """
    if n < 1:
        raise ValueError("n deve ser maior ou igual a 1")

    posicoes: list[int] = []
    colunas: set[int] = set()
    diagonais: set[int] = set()
    antidiagonais: set[int] = set()

    def posicionar(linha: int) -> Iterator[list[int]]:
        if linha == n:
            yield posicoes.copy()
            return
        for coluna in range(n):
            diagonal, antidiagonal = linha - coluna, linha + coluna
            if (
                coluna in colunas
                or diagonal in diagonais
                or antidiagonal in antidiagonais
            ):
                continue
            posicoes.append(coluna)
            colunas.add(coluna)
            diagonais.add(diagonal)
            antidiagonais.add(antidiagonal)
            yield from posicionar(linha + 1)
            posicoes.pop()
            colunas.remove(coluna)
            diagonais.remove(diagonal)
            antidiagonais.remove(antidiagonal)

    yield from posicionar(0)


def resolver_n_rainhas(n: int) -> list[int] | None:
    """Retorna a primeira solução para ``n`` rainhas, ou None se não existir.

    >>> resolver_n_rainhas(6)
    [1, 3, 5, 0, 2, 4]
    >>> resolver_n_rainhas(2) is None
    True
    """
    return next(gerar_solucoes(n), None)


def contar_solucoes(n: int) -> int:
    """Conta as soluções para ``n`` rainhas, incluindo rotações e reflexões.

    >>> contar_solucoes(6)
    4
    >>> contar_solucoes(8)
    92
    """
    return sum(1 for _ in gerar_solucoes(n))


def desenhar_tabuleiro(posicoes: list[int]) -> str:
    """Desenha uma solução, com ``R`` nas rainhas e ``.`` nas casas vazias.

    >>> print(desenhar_tabuleiro([1, 3, 0, 2]))
    . R . .
    . . . R
    R . . .
    . . R .
    >>> desenhar_tabuleiro([0])
    'R'
    """
    n = len(posicoes)
    return "\n".join(
        " ".join("R" if coluna == rainha else "." for coluna in range(n))
        for rainha in posicoes
    )
