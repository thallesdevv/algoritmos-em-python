"""Resolução de sudoku.

Preenche uma grade 9x9 de modo que cada linha, coluna e bloco 3x3 contenha os
dígitos de 1 a 9 sem repetição. Usa backtracking: tenta um dígito numa casa
vazia, avança e desfaz a escolha quando chega a um beco sem saída.

Duas ideias reduzem bastante a busca:

- Máscaras de bits guardam os dígitos já usados em cada linha, coluna e bloco,
  então os candidatos de uma casa saem em O(1).
- A próxima casa é sempre a que tem menos candidatos, o que faz os becos sem
  saída aparecerem cedo.

Complexidade: O(9^v) de tempo no pior caso, com v casas vazias (na prática,
muito menos), e O(v) de memória.
"""

from collections.abc import Sequence

TAMANHO = 9
TODOS_OS_DIGITOS = 0b1111111110  # bits 1 a 9 ligados


def _bloco(linha: int, coluna: int) -> int:
    """Retorna o índice (0 a 8) do bloco 3x3 que contém a casa.

    >>> _bloco(0, 0)
    0
    >>> _bloco(4, 8)
    5
    """
    return linha // 3 * 3 + coluna // 3


def resolver_sudoku(grade: Sequence[Sequence[int]]) -> list[list[int]] | None:
    """Retorna uma solução da ``grade``, ou None se não houver solução.

    Casas vazias são representadas por 0. A grade recebida não é alterada. Se
    houver mais de uma solução, retorna a primeira encontrada.

    Levanta ValueError se a grade não for 9x9, tiver valores fora de 0 a 9 ou
    já começar com um dígito repetido numa linha, coluna ou bloco.

    >>> grade = [
    ...     [5, 3, 0, 0, 7, 0, 0, 0, 0],
    ...     [6, 0, 0, 1, 9, 5, 0, 0, 0],
    ...     [0, 9, 8, 0, 0, 0, 0, 6, 0],
    ...     [8, 0, 0, 0, 6, 0, 0, 0, 3],
    ...     [4, 0, 0, 8, 0, 3, 0, 0, 1],
    ...     [7, 0, 0, 0, 2, 0, 0, 0, 6],
    ...     [0, 6, 0, 0, 0, 0, 2, 8, 0],
    ...     [0, 0, 0, 4, 1, 9, 0, 0, 5],
    ...     [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ... ]
    >>> resolver_sudoku(grade)[0]
    [5, 3, 4, 6, 7, 8, 9, 1, 2]
    >>> resolver_sudoku([[1, 2, 3]])
    Traceback (most recent call last):
        ...
    ValueError: a grade deve ter 9 linhas e 9 colunas
    """
    if len(grade) != TAMANHO or any(len(linha) != TAMANHO for linha in grade):
        raise ValueError("a grade deve ter 9 linhas e 9 colunas")

    solucao = [list(linha) for linha in grade]
    linhas = [0] * TAMANHO
    colunas = [0] * TAMANHO
    blocos = [0] * TAMANHO
    vazias: list[tuple[int, int]] = []

    for i in range(TAMANHO):
        for j in range(TAMANHO):
            digito = solucao[i][j]
            if not isinstance(digito, int) or not 0 <= digito <= 9:
                raise ValueError("cada casa deve ter um inteiro de 0 a 9")
            if digito == 0:
                vazias.append((i, j))
                continue
            bit = 1 << digito
            if (linhas[i] | colunas[j] | blocos[_bloco(i, j)]) & bit:
                raise ValueError(f"dígito {digito} repetido na grade")
            linhas[i] |= bit
            colunas[j] |= bit
            blocos[_bloco(i, j)] |= bit

    def candidatos(casa: tuple[int, int]) -> int:
        i, j = casa
        usados = linhas[i] | colunas[j] | blocos[_bloco(i, j)]
        return TODOS_OS_DIGITOS & ~usados

    def preencher() -> bool:
        if not vazias:
            return True

        # Escolhe a casa com menos candidatos e a tira da lista de vazias.
        posicao = min(
            range(len(vazias)), key=lambda p: candidatos(vazias[p]).bit_count()
        )
        vazias[posicao], vazias[-1] = vazias[-1], vazias[posicao]
        casa = vazias.pop()
        i, j = casa
        bloco = _bloco(i, j)

        restantes = candidatos(casa)
        while restantes:
            bit = restantes & -restantes  # menor candidato ainda não testado
            restantes ^= bit
            linhas[i] |= bit
            colunas[j] |= bit
            blocos[bloco] |= bit
            solucao[i][j] = bit.bit_length() - 1
            if preencher():
                return True
            linhas[i] ^= bit
            colunas[j] ^= bit
            blocos[bloco] ^= bit

        solucao[i][j] = 0
        vazias.append(casa)
        return False

    return solucao if preencher() else None
