"""Validação de parênteses balanceados.

Percorre o texto guardando numa pilha cada símbolo de abertura. Ao encontrar um
fechamento, ele precisa casar com a abertura mais recente, que está no topo da
pilha. O texto é balanceado se nenhum fechamento falhar e a pilha terminar vazia.
Trata ``()``, ``[]`` e ``{}``; os demais caracteres são ignorados.

Complexidade: O(n) de tempo, O(n) de memória no pior caso (só aberturas).
"""

PARES = {")": "(", "]": "[", "}": "{"}
ABERTURAS = frozenset(PARES.values())


def posicao_do_erro(texto: str) -> int:
    """Retorna o índice do primeiro símbolo sem par, ou -1 se houver equilíbrio.

    Um fechamento incorreto é apontado assim que aparece. Se só sobrarem
    aberturas, o índice é o da primeira que não foi fechada.

    >>> posicao_do_erro("(a + b) * [c]")
    -1
    >>> posicao_do_erro("(a + b]")
    6
    >>> posicao_do_erro("()((")
    2
    """
    if not isinstance(texto, str):
        raise ValueError("a entrada deve ser uma string")

    pilha: list[int] = []
    for indice, caractere in enumerate(texto):
        if caractere in ABERTURAS:
            pilha.append(indice)
        elif caractere in PARES:
            if not pilha or texto[pilha[-1]] != PARES[caractere]:
                return indice
            pilha.pop()
    return pilha[0] if pilha else -1


def parenteses_balanceados(texto: str) -> bool:
    """Indica se todos os símbolos de ``texto`` abrem e fecham na ordem correta.

    >>> parenteses_balanceados("{[()]}")
    True
    >>> parenteses_balanceados("([)]")
    False
    """
    return posicao_do_erro(texto) == -1
