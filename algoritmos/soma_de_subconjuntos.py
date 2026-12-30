"""Soma de subconjuntos.

Dado um conjunto de inteiros e um alvo, procura um subconjunto cuja soma seja
exatamente o alvo. A busca é um backtracking: para cada número há duas escolhas,
incluir ou não incluir. Um ramo é abandonado quando nem a menor nem a maior soma
possível com os números restantes permite chegar ao que falta.

Ao procurar uma única solução, os estados (posição, quanto falta) já visitados
são lembrados, para que o mesmo subproblema não seja explorado duas vezes.

Complexidade, com S = soma dos valores absolutos dos números:
- encontrar um subconjunto: O(min(2^n, n * S)) de tempo e memória;
- listar todos: O(n * 2^n) de tempo no pior caso, pois pode haver um número
  exponencial de respostas.
"""

from collections import Counter
from collections.abc import Sequence


def _validar(numeros: Sequence[int], alvo: int) -> None:
    for valor in (*numeros, alvo):
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise ValueError("os números e o alvo devem ser inteiros")


def _limites_restantes(numeros: Sequence[int]) -> tuple[list[int], list[int]]:
    """Retorna a menor e a maior soma possível a partir de cada posição.

    >>> _limites_restantes([3, -2, 5])
    ([-2, -2, 0, 0], [8, 5, 5, 0])
    >>> _limites_restantes([])
    ([0], [0])
    """
    menores = [0] * (len(numeros) + 1)
    maiores = [0] * (len(numeros) + 1)
    for i in range(len(numeros) - 1, -1, -1):
        menores[i] = menores[i + 1] + min(numeros[i], 0)
        maiores[i] = maiores[i + 1] + max(numeros[i], 0)
    return menores, maiores


def soma_de_subconjuntos(numeros: Sequence[int], alvo: int) -> list[int] | None:
    """Retorna um subconjunto de ``numeros`` que soma ``alvo``, ou None.

    Cada posição pode ser usada no máximo uma vez, e a ordem original é mantida.
    O subconjunto vazio soma zero.

    >>> soma_de_subconjuntos([3, 34, 4, 12, 5, 2], 9)
    [3, 4, 2]
    >>> soma_de_subconjuntos([3, 34, 4, 12, 5, 2], 30) is None
    True
    >>> soma_de_subconjuntos([7, -3, 2], -1)
    [-3, 2]
    """
    _validar(numeros, alvo)
    menores, maiores = _limites_restantes(numeros)
    visitados: set[tuple[int, int]] = set()
    # As escolhas formam uma lista encadeada: (número, escolhas anteriores).
    pilha: list[tuple[int, int, tuple | None]] = [(0, alvo, None)]
    while pilha:
        i, falta, escolhas = pilha.pop()
        if falta == 0:
            subconjunto = []
            while escolhas is not None:
                numero, escolhas = escolhas
                subconjunto.append(numero)
            return subconjunto[::-1]
        if not menores[i] <= falta <= maiores[i] or (i, falta) in visitados:
            continue
        visitados.add((i, falta))
        # Aqui i < len(numeros): no fim da lista os dois limites são zero.
        pilha.append((i + 1, falta, escolhas))
        pilha.append((i + 1, falta - numeros[i], (numeros[i], escolhas)))
    return None


def todos_os_subconjuntos_com_soma(
    numeros: Sequence[int], alvo: int
) -> list[list[int]]:
    """Retorna todos os subconjuntos de ``numeros`` que somam ``alvo``.

    Subconjuntos com os mesmos valores aparecem uma única vez, mesmo que
    ``numeros`` tenha repetições. Cada um vem em ordem crescente.

    >>> todos_os_subconjuntos_com_soma([1, 2, 3, 4, 5], 5)
    [[1, 4], [2, 3], [5]]
    >>> todos_os_subconjuntos_com_soma([2, 2, 2], 4)
    [[2, 2]]
    >>> todos_os_subconjuntos_com_soma([2, 4], 5)
    []
    """
    _validar(numeros, alvo)
    grupos = sorted(Counter(numeros).items())
    menores, maiores = _limites_restantes(
        [valor * quantidade for valor, quantidade in grupos]
    )
    solucoes = []
    pilha: list[tuple[int, int, list[int]]] = [(0, alvo, [])]
    while pilha:
        i, falta, escolhidos = pilha.pop()
        if not menores[i] <= falta <= maiores[i]:
            continue
        if i == len(grupos):
            solucoes.append(escolhidos)
            continue
        valor, quantidade = grupos[i]
        for copias in range(quantidade + 1):
            pilha.append(
                (i + 1, falta - copias * valor, escolhidos + [valor] * copias)
            )
    return solucoes
