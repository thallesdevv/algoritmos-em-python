"""Torre de Hanói.

Move uma pilha de discos de um pino para outro, um disco por vez, sem nunca
colocar um disco maior sobre um menor. Para mover n discos, a ideia recursiva é:
mover os n - 1 menores para o pino auxiliar, mover o maior para o destino e
mover os n - 1 menores do auxiliar para o destino.

Complexidade: O(2^n) de tempo, pois são necessários 2^n - 1 movimentos, e O(n)
de memória para a recursão (os movimentos são gerados sob demanda).
"""

from collections.abc import Iterator


def _validar_discos(discos: int) -> None:
    if discos < 0:
        raise ValueError("a quantidade de discos não pode ser negativa")


def torre_de_hanoi(
    discos: int, origem: str = "A", destino: str = "C", auxiliar: str = "B"
) -> Iterator[tuple[int, str, str]]:
    """Gera os movimentos ``(disco, de, para)`` da solução ótima.

    Os discos são numerados de 1 (o menor) a ``discos`` (o maior). Lança
    ``ValueError`` se ``discos`` for negativo ou se os pinos não forem distintos.

    >>> list(torre_de_hanoi(2))
    [(1, 'A', 'B'), (2, 'A', 'C'), (1, 'B', 'C')]
    >>> list(torre_de_hanoi(1, "X", "Y", "Z"))
    [(1, 'X', 'Y')]
    >>> list(torre_de_hanoi(0))
    []
    """
    _validar_discos(discos)
    if len({origem, destino, auxiliar}) != 3:
        raise ValueError("os três pinos devem ser distintos")
    return _mover(discos, origem, destino, auxiliar)


def _mover(
    discos: int, origem: str, destino: str, auxiliar: str
) -> Iterator[tuple[int, str, str]]:
    if discos == 0:
        return
    yield from _mover(discos - 1, origem, auxiliar, destino)
    yield discos, origem, destino
    yield from _mover(discos - 1, auxiliar, destino, origem)


def minimo_de_movimentos(discos: int) -> int:
    """Retorna o número mínimo de movimentos, 2^n - 1, para ``discos`` discos.

    >>> minimo_de_movimentos(3)
    7
    >>> minimo_de_movimentos(64)
    18446744073709551615
    """
    _validar_discos(discos)
    return 2**discos - 1
