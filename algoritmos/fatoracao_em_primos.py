"""Fatoração em números primos.

Todo inteiro maior que 1 se escreve de forma única como produto de primos
(teorema fundamental da aritmética). A divisão por tentativa encontra esses
primos: para cada candidato a divisor, em ordem crescente, divide o número
enquanto for possível. Como os fatores menores já foram retirados, todo
divisor encontrado é primo.

Basta testar candidatos até a raiz quadrada do que resta: se sobrar um valor
maior que 1, ele próprio é primo. Depois do 2 e do 3, só é preciso testar
números da forma 6k - 1 e 6k + 1, pois os demais são múltiplos de 2 ou de 3.

Complexidade: O(√n) divisões no pior caso (n primo) e O(log n) de memória
para guardar os fatores.
"""

from collections.abc import Iterator


def _candidatos() -> Iterator[int]:
    """Gera 2, 3 e depois os números da forma 6k - 1 e 6k + 1."""
    yield 2
    yield 3
    candidato = 5
    while True:
        yield candidato
        yield candidato + 2
        candidato += 6


def fatorar(numero: int) -> list[int]:
    """Retorna os fatores primos de ``numero`` em ordem crescente, com repetição.

    O número 1 é o produto vazio, por isso não tem fatores.

    >>> fatorar(60)
    [2, 2, 3, 5]
    >>> fatorar(97)
    [97]
    >>> fatorar(1)
    []
    """
    if isinstance(numero, bool) or not isinstance(numero, int):
        raise ValueError("o número deve ser inteiro")
    if numero < 1:
        raise ValueError("o número deve ser maior ou igual a 1")

    fatores: list[int] = []
    restante = numero
    for divisor in _candidatos():
        if divisor * divisor > restante:
            break
        while restante % divisor == 0:
            fatores.append(divisor)
            restante //= divisor
    if restante > 1:
        fatores.append(restante)
    return fatores


def fatorar_com_expoentes(numero: int) -> dict[int, int]:
    """Retorna um dicionário que associa cada fator primo ao seu expoente.

    >>> fatorar_com_expoentes(360)
    {2: 3, 3: 2, 5: 1}
    >>> fatorar_com_expoentes(1)
    {}
    """
    expoentes: dict[int, int] = {}
    for primo in fatorar(numero):
        expoentes[primo] = expoentes.get(primo, 0) + 1
    return expoentes
