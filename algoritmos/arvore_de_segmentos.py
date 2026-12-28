"""Árvore de segmentos.

Responde consultas sobre intervalos de uma sequência que muda ao longo do
tempo, como soma, mínimo ou máximo. As folhas guardam os elementos e cada nó
interno guarda a combinação dos seus dois filhos. Uma consulta junta apenas os
poucos nós que cobrem exatamente o intervalo pedido; uma atualização refaz
somente o caminho da folha até a raiz.

A árvore fica num vetor de tamanho ``2n``: a folha do elemento ``i`` está em
``n + i`` e os filhos do nó ``p`` estão em ``2p`` e ``2p + 1``. Qualquer função
associativa serve para combinar, mesmo que não seja comutativa.

Complexidade: O(n) para construir, O(log n) por atualização ou consulta e
O(n) de memória, supondo que combinar dois valores custe O(1).
"""

from collections.abc import Callable, Iterable
from typing import Any


class ArvoreDeSegmentos:
    """Consultas em intervalo com atualização pontual.

    >>> arvore = ArvoreDeSegmentos([5, 2, 8, 1, 9], min)
    >>> arvore.consultar(0, 3)
    2
    >>> arvore.atualizar(1, 7)
    >>> arvore.consultar(0, 3)
    5
    """

    def __init__(
        self, valores: Iterable[Any], combinar: Callable[[Any, Any], Any]
    ) -> None:
        """Constrói a árvore em O(n), das folhas para a raiz.

        ``combinar`` recebe dois valores e precisa ser associativa.

        >>> len(ArvoreDeSegmentos([4, 6, 1], max))
        3
        >>> len(ArvoreDeSegmentos([], max))
        0
        """
        folhas = list(valores)
        self._tamanho = len(folhas)
        self._combinar = combinar
        self._nos = [None] * self._tamanho + folhas
        for no in range(self._tamanho - 1, 0, -1):
            self._nos[no] = combinar(self._nos[2 * no], self._nos[2 * no + 1])

    def __len__(self) -> int:
        return self._tamanho

    def atualizar(self, indice: int, valor: Any) -> None:
        """Troca o elemento em ``indice`` (contando a partir de 0) por ``valor``.

        >>> arvore = ArvoreDeSegmentos([1, 2, 3], max)
        >>> arvore.atualizar(0, 10)
        >>> arvore.consultar(0, 3)
        10
        >>> arvore.atualizar(3, 1)
        Traceback (most recent call last):
            ...
        ValueError: indice fora do intervalo
        """
        if not 0 <= indice < self._tamanho:
            raise ValueError("indice fora do intervalo")
        no = self._tamanho + indice
        self._nos[no] = valor
        no //= 2
        while no >= 1:
            self._nos[no] = self._combinar(self._nos[2 * no], self._nos[2 * no + 1])
            no //= 2

    def consultar(self, inicio: int, fim: int) -> Any:
        """Combina os elementos de ``inicio`` até ``fim``, sem incluir ``fim``.

        O intervalo não pode ser vazio, pois nem toda função tem um valor
        neutro para devolver nesse caso.

        >>> ArvoreDeSegmentos([3, 1, 4, 1, 5], lambda a, b: a + b).consultar(1, 4)
        6
        >>> ArvoreDeSegmentos(["a", "b", "c"], lambda a, b: a + b).consultar(0, 3)
        'abc'
        """
        if not 0 <= inicio < fim <= self._tamanho:
            raise ValueError("intervalo invalido")
        # Nós que cobrem o intervalo, separados por lado para manter a ordem.
        esquerda: list[Any] = []
        direita: list[Any] = []
        i, j = inicio + self._tamanho, fim + self._tamanho
        while i < j:
            if i % 2 == 1:
                esquerda.append(self._nos[i])
                i += 1
            if j % 2 == 1:
                j -= 1
                direita.append(self._nos[j])
            i //= 2
            j //= 2
        partes = esquerda + direita[::-1]
        resultado = partes[0]
        for parte in partes[1:]:
            resultado = self._combinar(resultado, parte)
        return resultado
