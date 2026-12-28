"""Skip list.

Lista ligada ordenada com vários níveis. O nível 0 liga todos os valores; cada
nível acima liga só uma parte dos que estão no nível de baixo e funciona como
uma via expressa. A busca começa no nível mais alto, avança enquanto o próximo
valor for menor que o procurado e então desce um nível, pulando assim a maior
parte da lista.

O número de níveis de cada nó é sorteado na inserção: todo nó está no nível 0 e
sobe mais um nível com probabilidade 1/2. Isso mantém a estrutura equilibrada
na média, sem as rotações de uma árvore balanceada, qualquer que seja a ordem
de chegada dos valores. Como o nível 0 é uma lista ordenada, percorrer um
intervalo de valores é simples. Valores repetidos não são guardados.

Complexidade: O(log n) de tempo esperado para inserir, remover e buscar; O(n)
no pior caso, muito improvável. O(log n + k) esperado para listar um intervalo
com k valores. O(n) de memória esperada, com 2 ligações por nó em média.
"""

import random
from collections.abc import Iterable, Iterator
from typing import Any

_MAXIMO_DE_NIVEIS = 32


class _No:
    """Nó da skip list: valor e o próximo nó em cada nível de que participa.

    >>> _No(1, 3).valor
    1
    >>> _No(1, 3).proximos
    [None, None, None]
    """

    __slots__ = ("valor", "proximos")

    def __init__(self, valor: Any, niveis: int) -> None:
        self.valor = valor
        self.proximos: list[_No | None] = [None] * niveis


class SkipList:
    """Conjunto ordenado em níveis, opcionalmente iniciado com ``itens``.

    ``semente`` torna o sorteio dos níveis reproduzível. Ela muda só a
    organização interna, nunca o resultado das operações.

    >>> lista = SkipList([5, 2, 8, 1])
    >>> lista
    SkipList([1, 2, 5, 8])
    >>> 8 in lista
    True
    """

    def __init__(
        self, itens: Iterable[Any] = (), semente: int | None = None
    ) -> None:
        # A cabeça não guarda valor: é o ponto de partida de todos os níveis.
        self._cabeca = _No(None, 1)
        self._tamanho = 0
        self._sorteio = random.Random(semente)
        for item in itens:
            self.inserir(item)

    def _sortear_niveis(self) -> int:
        """Sorteia em quantos níveis um nó novo vai participar.

        >>> 1 <= SkipList()._sortear_niveis() <= 32
        True
        >>> lista = SkipList(semente=1)
        >>> min(lista._sortear_niveis() for _ in range(100))
        1
        """
        niveis = 1
        while niveis < _MAXIMO_DE_NIVEIS and self._sorteio.random() < 0.5:
            niveis += 1
        return niveis

    def _anteriores(self, valor: Any) -> list[_No]:
        """Retorna, para cada nível, o último nó com valor menor que ``valor``.

        Quando não há nenhum, o nó retornado é a cabeça.

        >>> SkipList([1, 3, 5])._anteriores(4)[0].valor
        3
        >>> lista = SkipList([1, 3, 5])
        >>> lista._anteriores(1)[0] is lista._cabeca
        True
        """
        atual = self._cabeca
        anteriores = [atual] * len(atual.proximos)
        for nivel in range(len(anteriores) - 1, -1, -1):
            proximo = atual.proximos[nivel]
            while proximo is not None and proximo.valor < valor:
                atual = proximo
                proximo = atual.proximos[nivel]
            anteriores[nivel] = atual
        return anteriores

    def inserir(self, valor: Any) -> bool:
        """Insere ``valor`` e indica se ele foi inserido.

        Retorna ``False``, sem alterar a lista, se o valor já existir. Lança
        ``ValueError`` se ele não for igual a si mesmo, como NaN, pois não
        haveria como ordená-lo.

        >>> lista = SkipList()
        >>> lista.inserir(3)
        True
        >>> lista.inserir(3)
        False
        >>> lista.inserir(float("nan"))
        Traceback (most recent call last):
            ...
        ValueError: valor não ordenável: nan
        """
        if valor != valor:
            raise ValueError(f"valor não ordenável: {valor!r}")
        anteriores = self._anteriores(valor)
        seguinte = anteriores[0].proximos[0]
        if seguinte is not None and seguinte.valor == valor:
            return False
        novo = _No(valor, self._sortear_niveis())
        while len(self._cabeca.proximos) < len(novo.proximos):
            self._cabeca.proximos.append(None)
            anteriores.append(self._cabeca)
        for nivel in range(len(novo.proximos)):
            novo.proximos[nivel] = anteriores[nivel].proximos[nivel]
            anteriores[nivel].proximos[nivel] = novo
        self._tamanho += 1
        return True

    def remover(self, valor: Any) -> None:
        """Remove ``valor``, ou lança ``ValueError`` se ele não existir.

        >>> lista = SkipList([5, 2, 8])
        >>> lista.remover(5)
        >>> lista
        SkipList([2, 8])
        >>> lista.remover(7)
        Traceback (most recent call last):
            ...
        ValueError: valor não encontrado: 7
        """
        anteriores = self._anteriores(valor)
        alvo = anteriores[0].proximos[0]
        if alvo is None or alvo.valor != valor:
            raise ValueError(f"valor não encontrado: {valor!r}")
        for nivel, proximo in enumerate(alvo.proximos):
            anteriores[nivel].proximos[nivel] = proximo
        # Descarta os níveis do topo que ficaram vazios, mantendo o nível 0.
        niveis = self._cabeca.proximos
        while len(niveis) > 1 and niveis[-1] is None:
            niveis.pop()
        self._tamanho -= 1

    def intervalo(self, inicio: Any, fim: Any) -> list[Any]:
        """Retorna em ordem os valores entre ``inicio`` e ``fim``, inclusive.

        Lança ``ValueError`` se ``inicio`` for maior que ``fim``.

        >>> SkipList([10, 20, 30, 40]).intervalo(15, 30)
        [20, 30]
        >>> SkipList([10, 20, 30, 40]).intervalo(21, 29)
        []
        >>> SkipList([10, 20]).intervalo(5, 1)
        Traceback (most recent call last):
            ...
        ValueError: início maior que o fim: 5 > 1
        """
        if inicio > fim:
            raise ValueError(f"início maior que o fim: {inicio!r} > {fim!r}")
        valores = []
        atual = self._anteriores(inicio)[0].proximos[0]
        while atual is not None and atual.valor <= fim:
            valores.append(atual.valor)
            atual = atual.proximos[0]
        return valores

    def __contains__(self, valor: Any) -> bool:
        """Indica se ``valor`` está na lista.

        >>> 2 in SkipList([5, 2, 8])
        True
        >>> 7 in SkipList([5, 2, 8])
        False
        """
        seguinte = self._anteriores(valor)[0].proximos[0]
        return seguinte is not None and seguinte.valor == valor

    def __len__(self) -> int:
        """Retorna a quantidade de valores.

        >>> len(SkipList())
        0
        >>> len(SkipList([1, 2, 2]))
        2
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Any]:
        """Percorre os valores em ordem crescente.

        >>> list(SkipList([3, 1, 2]))
        [1, 2, 3]
        >>> list(SkipList())
        []
        """
        atual = self._cabeca.proximos[0]
        while atual is not None:
            yield atual.valor
            atual = atual.proximos[0]

    def __repr__(self) -> str:
        """Mostra os valores em ordem crescente.

        >>> SkipList([2, 1])
        SkipList([1, 2])
        >>> SkipList()
        SkipList([])
        """
        return f"SkipList({list(self)!r})"
