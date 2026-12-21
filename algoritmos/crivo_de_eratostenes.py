"""Crivo de Eratóstenes.

Encontra todos os números primos até um limite. Começa supondo que todo
número a partir de 2 é primo e, para cada primo p encontrado, risca os seus
múltiplos. O que sobra sem riscar é primo.

Duas observações economizam trabalho: os múltiplos de p menores que p * p já
foram riscados por primos menores, então basta começar em p * p; e, pelo
mesmo motivo, só é preciso riscar múltiplos dos primos até a raiz quadrada
do limite.

Complexidade: O(n log log n) de tempo, O(n) de memória, em que n é o limite.
"""


def crivo_de_eratostenes(limite: int) -> list[int]:
    """Retorna, em ordem crescente, os primos menores ou iguais a ``limite``.

    Levanta ``ValueError`` se ``limite`` não for um inteiro ou for negativo.

    >>> crivo_de_eratostenes(20)
    [2, 3, 5, 7, 11, 13, 17, 19]
    >>> crivo_de_eratostenes(2)
    [2]
    >>> crivo_de_eratostenes(1)
    []
    """
    if not isinstance(limite, int) or isinstance(limite, bool):
        raise ValueError("limite deve ser um inteiro")
    if limite < 0:
        raise ValueError("limite não pode ser negativo")
    if limite < 2:
        return []

    eh_primo = [True] * (limite + 1)
    eh_primo[0] = eh_primo[1] = False
    candidato = 2
    while candidato * candidato <= limite:
        if eh_primo[candidato]:
            for multiplo in range(candidato * candidato, limite + 1, candidato):
                eh_primo[multiplo] = False
        candidato += 1
    return [numero for numero, primo in enumerate(eh_primo) if primo]
