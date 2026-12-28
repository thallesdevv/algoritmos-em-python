"""Treap.

Árvore binária de busca em que cada nó recebe também uma prioridade sorteada. A
árvore obedece a duas regras ao mesmo tempo: os valores seguem a ordem de busca
(menores à esquerda, maiores à direita) e as prioridades seguem a ordem de um
heap (nenhum filho tem prioridade maior que a do pai). O nome junta "tree" e
"heap".

O formato da árvore é o mesmo que se teria inserindo os valores em ordem
aleatória, por isso ela tende a ficar balanceada mesmo que os valores cheguem
já ordenados. Tudo é feito com duas operações, sem rotações: dividir uma árvore
em duas a partir de um valor e juntar duas árvores vizinhas. Cada nó guarda
ainda o tamanho da sua subárvore, o que permite achar o k-ésimo menor valor.
Valores repetidos não são guardados.

Complexidade: O(log n) de tempo esperado para inserir, remover, buscar e achar
o k-ésimo; O(n) no pior caso, muito improvável. O(n) para percorrer. O(n) de
memória para os nós, mais O(log n) esperado de pilha de recursão.
"""

import random
from collections.abc import Iterable, Iterator
from typing import Any


class _No:
    """Nó da treap: valor, prioridade, os dois filhos e o tamanho da subárvore.

    >>> _No(1, 0.5).valor
    1
    >>> _No(1, 0.5).tamanho
    1
    """

    __slots__ = ("valor", "prioridade", "esquerda", "direita", "tamanho")

    def __init__(self, valor: Any, prioridade: float) -> None:
        self.valor = valor
        self.prioridade = prioridade
        self.esquerda: _No | None = None
        self.direita: _No | None = None
        self.tamanho = 1


def _tamanho(no: _No | None) -> int:
    """Retorna a quantidade de nós da subárvore de ``no``; 0 se for vazia.

    >>> _tamanho(None)
    0
    >>> _tamanho(_No(1, 0.5))
    1
    """
    return 0 if no is None else no.tamanho


def _atualizar_tamanho(no: _No) -> None:
    """Recalcula o tamanho de ``no`` a partir dos tamanhos dos filhos.

    >>> no = _No(2, 0.5)
    >>> no.esquerda = _No(1, 0.1)
    >>> no.tamanho
    1
    >>> _atualizar_tamanho(no)
    >>> no.tamanho
    2
    """
    no.tamanho = 1 + _tamanho(no.esquerda) + _tamanho(no.direita)


def _dividir(no: _No | None, valor: Any) -> tuple[_No | None, _No | None]:
    """Separa a subárvore em duas: os menores que ``valor`` e os demais.

    >>> _dividir(None, 1)
    (None, None)
    >>> menores, demais = _dividir(_juntar(_No(1, 0.2), _No(2, 0.7)), 2)
    >>> menores.valor, demais.valor
    (1, 2)
    """
    if no is None:
        return None, None
    if no.valor < valor:
        no.direita, demais = _dividir(no.direita, valor)
        _atualizar_tamanho(no)
        return no, demais
    menores, no.esquerda = _dividir(no.esquerda, valor)
    _atualizar_tamanho(no)
    return menores, no


def _juntar(menores: _No | None, maiores: _No | None) -> _No | None:
    """Une duas subárvores, com todo valor da primeira menor que os da segunda.

    A raiz de maior prioridade vira a raiz do resultado.

    >>> _juntar(None, _No(1, 0.5)).valor
    1
    >>> raiz = _juntar(_No(1, 0.2), _No(2, 0.7))
    >>> raiz.valor, raiz.esquerda.valor
    (2, 1)
    """
    if menores is None:
        return maiores
    if maiores is None:
        return menores
    if menores.prioridade >= maiores.prioridade:
        menores.direita = _juntar(menores.direita, maiores)
        _atualizar_tamanho(menores)
        return menores
    maiores.esquerda = _juntar(menores, maiores.esquerda)
    _atualizar_tamanho(maiores)
    return maiores


def _remover(no: _No, valor: Any) -> _No | None:
    """Remove ``valor``, que deve existir, e retorna a nova raiz da subárvore.

    O nó removido dá lugar à junção dos seus dois filhos.

    >>> _remover(_No(1, 0.5), 1) is None
    True
    >>> _remover(_juntar(_No(1, 0.2), _No(2, 0.7)), 2).valor
    1
    """
    if valor == no.valor:
        return _juntar(no.esquerda, no.direita)
    if valor < no.valor:
        no.esquerda = _remover(no.esquerda, valor)
    else:
        no.direita = _remover(no.direita, valor)
    _atualizar_tamanho(no)
    return no


class Treap:
    """Árvore de busca aleatorizada, opcionalmente iniciada com ``itens``.

    ``semente`` torna o sorteio das prioridades reproduzível. Ela muda só o
    formato interno da árvore, nunca o resultado das operações.

    >>> treap = Treap([5, 2, 8, 1])
    >>> treap
    Treap([1, 2, 5, 8])
    >>> 8 in treap
    True
    """

    def __init__(
        self, itens: Iterable[Any] = (), semente: int | None = None
    ) -> None:
        self._raiz: _No | None = None
        self._sorteio = random.Random(semente)
        for item in itens:
            self.inserir(item)

    def inserir(self, valor: Any) -> bool:
        """Insere ``valor`` e indica se ele foi inserido.

        Retorna ``False``, sem alterar a árvore, se o valor já existir. Lança
        ``ValueError`` se ele não for igual a si mesmo, como NaN, pois não
        haveria como ordená-lo.

        >>> treap = Treap()
        >>> treap.inserir(3)
        True
        >>> treap.inserir(3)
        False
        >>> treap.inserir(float("nan"))
        Traceback (most recent call last):
            ...
        ValueError: valor não ordenável: nan
        """
        if valor != valor:
            raise ValueError(f"valor não ordenável: {valor!r}")
        if valor in self:
            return False
        novo = _No(valor, self._sorteio.random())
        menores, maiores = _dividir(self._raiz, valor)
        self._raiz = _juntar(_juntar(menores, novo), maiores)
        return True

    def remover(self, valor: Any) -> None:
        """Remove ``valor``, ou lança ``ValueError`` se ele não existir.

        >>> treap = Treap([5, 2, 8])
        >>> treap.remover(5)
        >>> treap
        Treap([2, 8])
        >>> treap.remover(7)
        Traceback (most recent call last):
            ...
        ValueError: valor não encontrado: 7
        """
        if valor not in self:
            raise ValueError(f"valor não encontrado: {valor!r}")
        self._raiz = _remover(self._raiz, valor)

    def k_esimo(self, k: int) -> Any:
        """Retorna o k-ésimo menor valor, contando a partir de 1.

        Lança ``ValueError`` se ``k`` não estiver entre 1 e o tamanho.

        >>> Treap([50, 20, 80]).k_esimo(1)
        20
        >>> Treap([50, 20, 80]).k_esimo(3)
        80
        >>> Treap([50, 20, 80]).k_esimo(4)
        Traceback (most recent call last):
            ...
        ValueError: k deve estar entre 1 e 3: 4
        """
        if self._raiz is None:
            raise ValueError("a treap está vazia")
        if not 1 <= k <= len(self):
            raise ValueError(f"k deve estar entre 1 e {len(self)}: {k}")
        atual = self._raiz
        while True:
            posicao = _tamanho(atual.esquerda) + 1
            if k == posicao:
                return atual.valor
            if k < posicao:
                atual = atual.esquerda
            else:
                k -= posicao
                atual = atual.direita

    def __contains__(self, valor: Any) -> bool:
        """Indica se ``valor`` está na árvore.

        >>> 2 in Treap([5, 2, 8])
        True
        >>> 7 in Treap([5, 2, 8])
        False
        """
        atual = self._raiz
        while atual is not None and atual.valor != valor:
            atual = atual.esquerda if valor < atual.valor else atual.direita
        return atual is not None

    def __len__(self) -> int:
        """Retorna a quantidade de valores.

        >>> len(Treap())
        0
        >>> len(Treap([1, 2, 2]))
        2
        """
        return _tamanho(self._raiz)

    def __iter__(self) -> Iterator[Any]:
        """Percorre os valores em ordem crescente.

        >>> list(Treap([3, 1, 2]))
        [1, 2, 3]
        >>> list(Treap())
        []
        """
        pendentes: list[_No] = []
        atual = self._raiz
        while pendentes or atual is not None:
            while atual is not None:
                pendentes.append(atual)
                atual = atual.esquerda
            atual = pendentes.pop()
            yield atual.valor
            atual = atual.direita

    def __repr__(self) -> str:
        """Mostra os valores em ordem crescente.

        >>> Treap([2, 1])
        Treap([1, 2])
        >>> Treap()
        Treap([])
        """
        return f"Treap({list(self)!r})"
