"""Árvore AVL.

Árvore binária de busca que se mantém balanceada: em todo nó, as alturas das
duas subárvores diferem no máximo em 1. Cada nó guarda a própria altura e,
depois de inserir ou remover, os nós do caminho até a raiz são conferidos. Onde
a diferença chega a 2, uma ou duas rotações restauram o equilíbrio sem mudar a
ordem dos valores.

Com isso a altura nunca passa de cerca de 1,44 log2(n), mesmo que os valores
cheguem já ordenados, caso em que uma árvore de busca comum vira uma lista.
Valores repetidos não são guardados. O nome vem dos autores, Adelson-Velsky e
Landis.

Complexidade: O(log n) de tempo para inserir, remover, buscar e achar o mínimo
ou o máximo, inclusive no pior caso. O(n) para percorrer. O(n) de memória para
os nós, mais O(log n) de pilha de recursão ao inserir e remover.
"""

from collections.abc import Iterable, Iterator
from typing import Any


class _No:
    """Nó da árvore: um valor, os dois filhos e a altura da subárvore.

    >>> _No(1).valor
    1
    >>> _No(1).altura
    1
    """

    __slots__ = ("valor", "esquerda", "direita", "altura")

    def __init__(self, valor: Any) -> None:
        self.valor = valor
        self.esquerda: _No | None = None
        self.direita: _No | None = None
        self.altura = 1


def _altura(no: _No | None) -> int:
    """Retorna a altura da subárvore de ``no``; 0 se ela estiver vazia.

    >>> _altura(None)
    0
    >>> _altura(_No(1))
    1
    """
    return 0 if no is None else no.altura


def _atualizar_altura(no: _No) -> None:
    """Recalcula a altura de ``no`` a partir das alturas dos filhos.

    >>> no = _No(2)
    >>> no.esquerda = _No(1)
    >>> no.altura
    1
    >>> _atualizar_altura(no)
    >>> no.altura
    2
    """
    no.altura = 1 + max(_altura(no.esquerda), _altura(no.direita))


def _rotacionar_direita(no: _No) -> _No:
    """Sobe o filho esquerdo de ``no`` e retorna a nova raiz da subárvore.

    >>> no = _No(2)
    >>> no.esquerda = _No(1)
    >>> raiz = _rotacionar_direita(no)
    >>> raiz.valor, raiz.direita.valor
    (1, 2)
    """
    raiz = no.esquerda
    no.esquerda = raiz.direita
    raiz.direita = no
    _atualizar_altura(no)
    _atualizar_altura(raiz)
    return raiz


def _rotacionar_esquerda(no: _No) -> _No:
    """Sobe o filho direito de ``no`` e retorna a nova raiz da subárvore.

    >>> no = _No(1)
    >>> no.direita = _No(2)
    >>> raiz = _rotacionar_esquerda(no)
    >>> raiz.valor, raiz.esquerda.valor
    (2, 1)
    """
    raiz = no.direita
    no.direita = raiz.esquerda
    raiz.esquerda = no
    _atualizar_altura(no)
    _atualizar_altura(raiz)
    return raiz


def _balancear(no: _No) -> _No:
    """Atualiza a altura de ``no``, corrige o equilíbrio e retorna a nova raiz.

    Se o filho mais alto pende para o lado oposto ao de ``no``, ele é girado
    antes: é o caso da rotação dupla.

    >>> no = _No(3)
    >>> no.esquerda = _No(1)
    >>> no.esquerda.direita = _No(2)
    >>> no.esquerda.altura = 2
    >>> raiz = _balancear(no)
    >>> raiz.esquerda.valor, raiz.valor, raiz.direita.valor
    (1, 2, 3)
    >>> _balancear(raiz) is raiz
    True
    """
    _atualizar_altura(no)
    diferenca = _altura(no.esquerda) - _altura(no.direita)
    if diferenca > 1:
        if _altura(no.esquerda.esquerda) < _altura(no.esquerda.direita):
            no.esquerda = _rotacionar_esquerda(no.esquerda)
        return _rotacionar_direita(no)
    if diferenca < -1:
        if _altura(no.direita.direita) < _altura(no.direita.esquerda):
            no.direita = _rotacionar_direita(no.direita)
        return _rotacionar_esquerda(no)
    return no


def _inserir(no: _No | None, valor: Any) -> _No:
    """Insere ``valor``, ainda ausente, e retorna a nova raiz da subárvore.

    >>> _inserir(None, 1).valor
    1
    >>> _inserir(_inserir(_inserir(None, 1), 2), 3).valor
    2
    """
    if no is None:
        return _No(valor)
    if valor < no.valor:
        no.esquerda = _inserir(no.esquerda, valor)
    else:
        no.direita = _inserir(no.direita, valor)
    return _balancear(no)


def _remover(no: _No, valor: Any) -> _No | None:
    """Remove ``valor``, que deve existir, e retorna a nova raiz da subárvore.

    Um nó com dois filhos recebe o valor do seu sucessor, o menor da subárvore
    direita, que então é removido de lá.

    >>> _remover(_No(1), 1) is None
    True
    >>> _remover(_inserir(_No(1), 2), 1).valor
    2
    """
    if valor == no.valor:
        if no.esquerda is None:
            return no.direita
        if no.direita is None:
            return no.esquerda
        sucessor = no.direita
        while sucessor.esquerda is not None:
            sucessor = sucessor.esquerda
        no.valor = sucessor.valor
        no.direita = _remover(no.direita, sucessor.valor)
    elif valor < no.valor:
        no.esquerda = _remover(no.esquerda, valor)
    else:
        no.direita = _remover(no.direita, valor)
    return _balancear(no)


class ArvoreAVL:
    """Árvore de busca balanceada, opcionalmente iniciada com ``itens``.

    >>> arvore = ArvoreAVL([5, 2, 8, 1])
    >>> arvore
    ArvoreAVL([1, 2, 5, 8])
    >>> 8 in arvore
    True
    """

    def __init__(self, itens: Iterable[Any] = ()) -> None:
        self._raiz: _No | None = None
        self._tamanho = 0
        for item in itens:
            self.inserir(item)

    def inserir(self, valor: Any) -> bool:
        """Insere ``valor`` e indica se ele foi inserido.

        Retorna ``False``, sem alterar a árvore, se o valor já existir. Lança
        ``ValueError`` se ele não for igual a si mesmo, como NaN, pois não
        haveria como ordená-lo.

        >>> arvore = ArvoreAVL()
        >>> arvore.inserir(3)
        True
        >>> arvore.inserir(3)
        False
        >>> arvore.inserir(float("nan"))
        Traceback (most recent call last):
            ...
        ValueError: valor não ordenável: nan
        """
        if valor != valor:
            raise ValueError(f"valor não ordenável: {valor!r}")
        if valor in self:
            return False
        self._raiz = _inserir(self._raiz, valor)
        self._tamanho += 1
        return True

    def remover(self, valor: Any) -> None:
        """Remove ``valor``, ou lança ``ValueError`` se ele não existir.

        >>> arvore = ArvoreAVL([5, 2, 8])
        >>> arvore.remover(5)
        >>> arvore
        ArvoreAVL([2, 8])
        >>> arvore.remover(7)
        Traceback (most recent call last):
            ...
        ValueError: valor não encontrado: 7
        """
        if valor not in self:
            raise ValueError(f"valor não encontrado: {valor!r}")
        self._raiz = _remover(self._raiz, valor)
        self._tamanho -= 1

    def minimo(self) -> Any:
        """Retorna o menor valor, ou lança ``ValueError`` se não houver nenhum.

        >>> ArvoreAVL([5, 2, 8]).minimo()
        2
        >>> ArvoreAVL().minimo()
        Traceback (most recent call last):
            ...
        ValueError: a árvore está vazia
        """
        if self._raiz is None:
            raise ValueError("a árvore está vazia")
        atual = self._raiz
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual.valor

    def maximo(self) -> Any:
        """Retorna o maior valor, ou lança ``ValueError`` se não houver nenhum.

        >>> ArvoreAVL([5, 2, 8]).maximo()
        8
        >>> ArvoreAVL().maximo()
        Traceback (most recent call last):
            ...
        ValueError: a árvore está vazia
        """
        if self._raiz is None:
            raise ValueError("a árvore está vazia")
        atual = self._raiz
        while atual.direita is not None:
            atual = atual.direita
        return atual.valor

    def altura(self) -> int:
        """Retorna a quantidade de níveis da árvore; 0 se estiver vazia.

        >>> ArvoreAVL().altura()
        0
        >>> ArvoreAVL([1, 2, 3, 4, 5, 6, 7]).altura()
        3
        """
        return _altura(self._raiz)

    def __contains__(self, valor: Any) -> bool:
        """Indica se ``valor`` está na árvore.

        >>> 2 in ArvoreAVL([5, 2, 8])
        True
        >>> 7 in ArvoreAVL([5, 2, 8])
        False
        """
        atual = self._raiz
        while atual is not None and atual.valor != valor:
            atual = atual.esquerda if valor < atual.valor else atual.direita
        return atual is not None

    def __len__(self) -> int:
        """Retorna a quantidade de valores.

        >>> len(ArvoreAVL())
        0
        >>> len(ArvoreAVL([1, 2, 2]))
        2
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os valores em ordem crescente.

        >>> list(ArvoreAVL([3, 1, 2]))
        [1, 2, 3]
        >>> list(ArvoreAVL())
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

        >>> ArvoreAVL([2, 1])
        ArvoreAVL([1, 2])
        >>> ArvoreAVL()
        ArvoreAVL([])
        """
        return f"ArvoreAVL({list(self)!r})"
