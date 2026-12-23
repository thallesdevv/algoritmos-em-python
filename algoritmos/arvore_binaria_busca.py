"""Árvore binária de busca.

Cada nó guarda um valor e até dois filhos: à esquerda ficam só valores menores
que o dele, à direita só maiores. Assim, cada comparação descarta uma subárvore
inteira, e percorrer esquerda, nó e direita visita os valores em ordem. Valores
repetidos não são guardados.

Esta versão não se rebalanceia: inserir valores já ordenados gera uma árvore
em forma de lista, com altura n. Por isso as operações são iterativas, para não
esbarrar no limite de recursão do Python.

Complexidade: O(h) de tempo para inserir, buscar, remover e achar o mínimo ou o
máximo, em que h é a altura: O(log n) em média, O(n) no pior caso. O(n) para
percorrer ou medir a altura. O(n) de memória para os nós.
"""

from collections.abc import Iterable, Iterator
from typing import Any


class _No:
    """Nó da árvore: um valor e as referências para os dois filhos.

    >>> _No(1).valor
    1
    >>> _No(1).esquerda is None
    True
    """

    __slots__ = ("valor", "esquerda", "direita")

    def __init__(self, valor: Any) -> None:
        self.valor = valor
        self.esquerda: _No | None = None
        self.direita: _No | None = None


class ArvoreBinariaBusca:
    """Árvore binária de busca, opcionalmente iniciada com ``itens``.

    >>> arvore = ArvoreBinariaBusca([5, 2, 8, 1])
    >>> arvore
    ArvoreBinariaBusca([1, 2, 5, 8])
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

        >>> arvore = ArvoreBinariaBusca()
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
        pai, atual = None, self._raiz
        a_esquerda = False
        while atual is not None:
            if valor == atual.valor:
                return False
            a_esquerda = valor < atual.valor
            pai, atual = atual, atual.esquerda if a_esquerda else atual.direita
        self._religar(pai, a_esquerda, _No(valor))
        self._tamanho += 1
        return True

    def remover(self, valor: Any) -> None:
        """Remove ``valor``, mantendo a ordem dos demais.

        Um nó com dois filhos recebe o valor do seu sucessor, o menor da
        subárvore direita, e é o nó do sucessor que sai da árvore. Lança
        ``ValueError`` se o valor não estiver na árvore.

        >>> arvore = ArvoreBinariaBusca([5, 2, 8, 6, 9])
        >>> arvore.remover(5)
        >>> arvore
        ArvoreBinariaBusca([2, 6, 8, 9])
        >>> arvore.remover(7)
        Traceback (most recent call last):
            ...
        ValueError: valor não encontrado: 7
        """
        pai, atual = None, self._raiz
        a_esquerda = False
        while atual is not None and atual.valor != valor:
            a_esquerda = valor < atual.valor
            pai, atual = atual, atual.esquerda if a_esquerda else atual.direita
        if atual is None:
            raise ValueError(f"valor não encontrado: {valor!r}")
        if atual.esquerda is not None and atual.direita is not None:
            pai, sucessor, a_esquerda = atual, atual.direita, False
            while sucessor.esquerda is not None:
                pai, sucessor, a_esquerda = sucessor, sucessor.esquerda, True
            atual.valor = sucessor.valor
            atual = sucessor
        filho = atual.direita if atual.esquerda is None else atual.esquerda
        self._religar(pai, a_esquerda, filho)
        self._tamanho -= 1

    def _religar(self, pai: _No | None, a_esquerda: bool, filho: _No | None) -> None:
        """Coloca ``filho`` no lado indicado de ``pai``, ou na raiz sem ``pai``.

        >>> arvore = ArvoreBinariaBusca()
        >>> arvore._religar(None, False, _No(2))
        >>> arvore._religar(arvore._raiz, True, _No(1))
        >>> list(arvore)
        [1, 2]
        """
        if pai is None:
            self._raiz = filho
        elif a_esquerda:
            pai.esquerda = filho
        else:
            pai.direita = filho

    def minimo(self) -> Any:
        """Retorna o menor valor, ou lança ``ValueError`` se não houver nenhum.

        >>> ArvoreBinariaBusca([5, 2, 8]).minimo()
        2
        >>> ArvoreBinariaBusca().minimo()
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

        >>> ArvoreBinariaBusca([5, 2, 8]).maximo()
        8
        >>> ArvoreBinariaBusca().maximo()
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

        >>> ArvoreBinariaBusca([2, 1, 3]).altura()
        2
        >>> ArvoreBinariaBusca([1, 2, 3]).altura()
        3
        """
        niveis = 0
        nivel = [] if self._raiz is None else [self._raiz]
        while nivel:
            niveis += 1
            nivel = [
                filho
                for no in nivel
                for filho in (no.esquerda, no.direita)
                if filho is not None
            ]
        return niveis

    def __contains__(self, valor: Any) -> bool:
        """Indica se ``valor`` está na árvore.

        >>> 2 in ArvoreBinariaBusca([5, 2, 8])
        True
        >>> 7 in ArvoreBinariaBusca([5, 2, 8])
        False
        """
        atual = self._raiz
        while atual is not None and atual.valor != valor:
            atual = atual.esquerda if valor < atual.valor else atual.direita
        return atual is not None

    def __len__(self) -> int:
        """Retorna a quantidade de valores.

        >>> len(ArvoreBinariaBusca())
        0
        >>> len(ArvoreBinariaBusca([1, 2, 2]))
        2
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os valores em ordem crescente.

        >>> list(ArvoreBinariaBusca([3, 1, 2]))
        [1, 2, 3]
        >>> list(ArvoreBinariaBusca())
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

        >>> ArvoreBinariaBusca([2, 1])
        ArvoreBinariaBusca([1, 2])
        >>> ArvoreBinariaBusca()
        ArvoreBinariaBusca([])
        """
        return f"ArvoreBinariaBusca({list(self)!r})"
