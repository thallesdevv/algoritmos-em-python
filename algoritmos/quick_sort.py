"""Quick sort.

Algoritmo de divisão e conquista: escolhe um item da lista como pivô e
particiona os demais em três faixas, os menores que o pivô, os iguais a ele
e os maiores. A faixa dos iguais já está na posição final; as faixas dos
menores e dos maiores são ordenadas da mesma forma, recursivamente.

Esta implementação:
- escolhe o pivô pela mediana de três (primeiro, meio e último item), o
  que evita o pior caso em listas já ordenadas ou invertidas;
- usa a partição em três vias (bandeira holandesa), o que deixa listas com
  muitos itens repetidos em tempo linear;
- ordena primeiro a faixa menor recursivamente e trata a maior em laço,
  o que limita a pilha de recursão a O(log n).

Não é estável: itens iguais podem trocar de ordem relativa.

Complexidade:
- tempo: O(n log n) no melhor caso e no caso médio; O(n²) no pior caso,
  raro com a mediana de três;
- memória: O(n) para a cópia da entrada, mais O(log n) da pilha de
  recursão. A ordenação em si é feita no lugar, sem listas auxiliares.
"""

from collections.abc import Iterable
from typing import Any


def _vem_antes(a: Any, b: Any, decrescente: bool) -> bool:
    return b < a if decrescente else a < b


def _indice_mediana_de_tres(
    itens: list[Any], inicio: int, fim: int, decrescente: bool
) -> int:
    meio = (inicio + fim) // 2
    a, b, c = itens[inicio], itens[meio], itens[fim]
    if _vem_antes(a, b, decrescente):
        if _vem_antes(b, c, decrescente):
            return meio
        return fim if _vem_antes(a, c, decrescente) else inicio
    if _vem_antes(a, c, decrescente):
        return inicio
    return fim if _vem_antes(b, c, decrescente) else meio


def particionar(
    itens: list[Any], inicio: int, fim: int, decrescente: bool = False
) -> tuple[int, int]:
    """Particiona ``itens[inicio:fim + 1]`` no lugar em três faixas.

    Usa a mediana de três como pivô. Retorna ``(menor, maior)``: depois da
    chamada, ``itens[inicio:menor]`` vem antes do pivô na ordem pedida,
    ``itens[menor:maior + 1]`` é igual ao pivô e ``itens[maior + 1:fim + 1]``
    vem depois dele.

    >>> lista = [5, 1, 9, 5, 2, 5, 7]
    >>> particionar(lista, 0, len(lista) - 1)
    (2, 4)
    >>> lista
    [1, 2, 5, 5, 5, 7, 9]
    >>> lista = [3, 8, 1]
    >>> particionar(lista, 0, 2, decrescente=True)
    (1, 1)
    >>> lista
    [8, 3, 1]
    """
    pivo = itens[_indice_mediana_de_tres(itens, inicio, fim, decrescente)]
    menor, atual, maior = inicio, inicio, fim

    while atual <= maior:
        if _vem_antes(itens[atual], pivo, decrescente):
            itens[menor], itens[atual] = itens[atual], itens[menor]
            menor += 1
            atual += 1
        elif _vem_antes(pivo, itens[atual], decrescente):
            itens[atual], itens[maior] = itens[maior], itens[atual]
            maior -= 1
        else:
            atual += 1

    return menor, maior


def _ordenar(itens: list[Any], inicio: int, fim: int, decrescente: bool) -> None:
    while inicio < fim:
        menor, maior = particionar(itens, inicio, fim, decrescente)
        # Recursão na faixa menor, laço na maior: pilha limitada a O(log n).
        if menor - inicio < fim - maior:
            _ordenar(itens, inicio, menor - 1, decrescente)
            inicio = maior + 1
        else:
            _ordenar(itens, maior + 1, fim, decrescente)
            fim = menor - 1


def quick_sort(itens: Iterable[Any], decrescente: bool = False) -> list[Any]:
    """Retorna uma nova lista com os itens de ``itens`` ordenados.

    A entrada não é modificada. Com ``decrescente=True``, ordena do maior
    para o menor.

    >>> quick_sort([10, 7, 8, 9, 1, 5])
    [1, 5, 7, 8, 9, 10]
    >>> quick_sort([3, -1, 3, 0], decrescente=True)
    [3, 3, 0, -1]
    >>> quick_sort([])
    []
    >>> quick_sort(["caio", "ana", "bia"])
    ['ana', 'bia', 'caio']
    >>> quick_sort(None)
    Traceback (most recent call last):
        ...
    ValueError: itens deve ser um iteravel, nao None
    """
    if itens is None:
        raise ValueError("itens deve ser um iteravel, nao None")

    resultado = list(itens)
    _ordenar(resultado, 0, len(resultado) - 1, decrescente)
    return resultado
