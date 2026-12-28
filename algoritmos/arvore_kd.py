"""Árvore k-d.

Organiza pontos de k dimensões numa árvore binária. Cada nível divide o espaço
por um eixo: o primeiro compara a coordenada 0, o seguinte a coordenada 1 e
assim por diante, voltando ao eixo 0 depois do último. À esquerda de um nó
ficam os pontos com coordenada menor naquele eixo; à direita, os de coordenada
maior ou igual.

Na busca do vizinho mais próximo, um lado inteiro da divisão é descartado
quando a distância do alvo até ela já supera a melhor distância encontrada.

Complexidade, com n pontos e k fixo:
- construção: O(n log² n), ordenando os pontos em cada nível;
- inserção e pertinência: O(log n) em média, O(n) se a árvore desbalancear;
- vizinho mais próximo: O(log n) em média, O(n) no pior caso;
- busca em região: O(n^(1 - 1/k) + m) na árvore balanceada, com m resultados;
- memória: O(n).

A inserção não rebalanceia a árvore. Com muitas inserções, vale construir outra.
"""

from collections.abc import Iterable, Iterator, Sequence
from math import isfinite, sqrt

Ponto = tuple[float, ...]


class _No:
    """Nó com um ponto e as subárvores de cada lado da divisão."""

    __slots__ = ("ponto", "esquerda", "direita")

    def __init__(self, ponto: Ponto) -> None:
        self.ponto = ponto
        self.esquerda: _No | None = None
        self.direita: _No | None = None


def _distancia_ao_quadrado(a: Ponto, b: Ponto) -> float:
    """Retorna o quadrado da distância euclidiana entre ``a`` e ``b``.

    >>> _distancia_ao_quadrado((0, 0), (3, 4))
    25
    >>> _distancia_ao_quadrado((1,), (1,))
    0
    """
    return sum((x - y) * (x - y) for x, y in zip(a, b))


class ArvoreKD:
    """Conjunto de pontos com ``dimensoes`` coordenadas; repetidos contam uma vez.

    >>> arvore = ArvoreKD(2, [(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)])
    >>> arvore.vizinho_mais_proximo((9, 2))
    (8, 1)
    >>> (5, 4) in arvore
    True
    >>> len(arvore)
    6
    """

    def __init__(
        self, dimensoes: int, pontos: Iterable[Sequence[float]] = ()
    ) -> None:
        """Cria uma árvore balanceada com os ``pontos`` dados.

        >>> len(ArvoreKD(3))
        0
        >>> ArvoreKD(0)
        Traceback (most recent call last):
            ...
        ValueError: dimensoes deve ser um inteiro positivo
        """
        if (
            not isinstance(dimensoes, int)
            or isinstance(dimensoes, bool)
            or dimensoes < 1
        ):
            raise ValueError("dimensoes deve ser um inteiro positivo")
        self._dimensoes = dimensoes
        unicos = list(dict.fromkeys(self._validar(ponto) for ponto in pontos))
        self._tamanho = len(unicos)
        self._raiz = self._construir(unicos, 0)

    def _validar(self, ponto: Sequence[float]) -> Ponto:
        """Converte ``ponto`` em tupla, conferindo dimensões e valores.

        >>> ArvoreKD(2)._validar([1, 2])
        (1, 2)
        >>> ArvoreKD(2)._validar([1])
        Traceback (most recent call last):
            ...
        ValueError: o ponto deve ter 2 coordenada(s)
        """
        coordenadas = tuple(ponto)
        if len(coordenadas) != self._dimensoes:
            raise ValueError(f"o ponto deve ter {self._dimensoes} coordenada(s)")
        if not all(isfinite(valor) for valor in coordenadas):
            raise ValueError("as coordenadas devem ser finitas")
        return coordenadas

    def _construir(self, pontos: list[Ponto], eixo: int) -> _No | None:
        """Monta a subárvore usando a mediana do eixo como raiz.

        >>> ArvoreKD(1)._construir([(3,), (1,), (2,)], 0).ponto
        (2,)
        >>> ArvoreKD(1)._construir([], 0) is None
        True
        """
        if not pontos:
            return None
        pontos.sort(key=lambda ponto: ponto[eixo])
        meio = len(pontos) // 2
        # Recua até o primeiro empate: à esquerda só ficam valores menores.
        while meio > 0 and pontos[meio - 1][eixo] == pontos[meio][eixo]:
            meio -= 1
        no = _No(pontos[meio])
        proximo_eixo = (eixo + 1) % self._dimensoes
        no.esquerda = self._construir(pontos[:meio], proximo_eixo)
        no.direita = self._construir(pontos[meio + 1 :], proximo_eixo)
        return no

    def __len__(self) -> int:
        """Retorna a quantidade de pontos distintos.

        >>> len(ArvoreKD(1, [(1,), (2,)]))
        2
        >>> len(ArvoreKD(1, [(1,), (1,)]))
        1
        """
        return self._tamanho

    def __iter__(self) -> Iterator[Ponto]:
        """Percorre todos os pontos, sem ordem garantida.

        >>> sorted(ArvoreKD(2, [(3, 1), (1, 2)]))
        [(1, 2), (3, 1)]
        >>> list(ArvoreKD(2))
        []
        """
        pendentes = [self._raiz]
        while pendentes:
            no = pendentes.pop()
            if no is not None:
                yield no.ponto
                pendentes.append(no.direita)
                pendentes.append(no.esquerda)

    def __contains__(self, ponto: Sequence[float]) -> bool:
        """Diz se ``ponto`` está na árvore.

        >>> [1, 2] in ArvoreKD(2, [(1, 2)])
        True
        >>> (2, 1) in ArvoreKD(2, [(1, 2)])
        False
        """
        alvo = self._validar(ponto)
        no, eixo = self._raiz, 0
        while no is not None:
            if no.ponto == alvo:
                return True
            no = no.esquerda if alvo[eixo] < no.ponto[eixo] else no.direita
            eixo = (eixo + 1) % self._dimensoes
        return False

    def inserir(self, ponto: Sequence[float]) -> bool:
        """Insere ``ponto``; retorna False se ele já estava na árvore.

        >>> arvore = ArvoreKD(2)
        >>> arvore.inserir((1, 2))
        True
        >>> arvore.inserir((1, 2))
        False
        """
        novo = self._validar(ponto)
        if self._raiz is None:
            self._raiz = _No(novo)
            self._tamanho = 1
            return True
        no, eixo = self._raiz, 0
        while no.ponto != novo:
            lado = "esquerda" if novo[eixo] < no.ponto[eixo] else "direita"
            filho = getattr(no, lado)
            if filho is None:
                setattr(no, lado, _No(novo))
                self._tamanho += 1
                return True
            no = filho
            eixo = (eixo + 1) % self._dimensoes
        return False

    def vizinho_mais_proximo(self, alvo: Sequence[float]) -> Ponto:
        """Retorna o ponto mais próximo de ``alvo`` pela distância euclidiana.

        Em caso de empate, retorna qualquer um dos mais próximos.

        >>> ArvoreKD(2, [(0, 0), (5, 5)]).vizinho_mais_proximo((4, 3))
        (5, 5)
        >>> ArvoreKD(2).vizinho_mais_proximo((0, 0))
        Traceback (most recent call last):
            ...
        ValueError: a árvore está vazia
        """
        referencia = self._validar(alvo)
        if self._raiz is None:
            raise ValueError("a árvore está vazia")
        melhor = self._raiz.ponto
        menor = _distancia_ao_quadrado(melhor, referencia)
        # Cada item: nó, eixo e distância mínima (ao quadrado) até aquele lado.
        pendentes: list[tuple[_No | None, int, float]] = [(self._raiz, 0, 0)]
        while pendentes:
            no, eixo, limite = pendentes.pop()
            if no is None or limite >= menor:
                continue
            distancia = _distancia_ao_quadrado(no.ponto, referencia)
            if distancia < menor:
                melhor, menor = no.ponto, distancia
            diferenca = referencia[eixo] - no.ponto[eixo]
            if diferenca < 0:
                perto, longe = no.esquerda, no.direita
            else:
                perto, longe = no.direita, no.esquerda
            proximo_eixo = (eixo + 1) % self._dimensoes
            # O lado do alvo fica no topo da pilha para ser visitado antes.
            pendentes.append((longe, proximo_eixo, diferenca * diferenca))
            pendentes.append((perto, proximo_eixo, limite))
        return melhor

    def distancia_ao_vizinho(self, alvo: Sequence[float]) -> float:
        """Retorna a distância de ``alvo`` até o ponto mais próximo.

        >>> ArvoreKD(2, [(3, 4), (9, 9)]).distancia_ao_vizinho((0, 0))
        5.0
        >>> ArvoreKD(1, [(2,)]).distancia_ao_vizinho((2,))
        0.0
        """
        vizinho = self.vizinho_mais_proximo(alvo)
        return sqrt(_distancia_ao_quadrado(vizinho, self._validar(alvo)))

    def buscar_regiao(
        self, minimo: Sequence[float], maximo: Sequence[float]
    ) -> list[Ponto]:
        """Retorna os pontos dentro da caixa entre ``minimo`` e ``maximo``.

        As bordas fazem parte da caixa. A ordem do resultado não é garantida.

        >>> arvore = ArvoreKD(2, [(1, 1), (2, 5), (4, 3), (6, 2)])
        >>> sorted(arvore.buscar_regiao((1, 1), (4, 4)))
        [(1, 1), (4, 3)]
        >>> arvore.buscar_regiao((7, 7), (9, 9))
        []
        """
        inferior, superior = self._validar(minimo), self._validar(maximo)
        if any(a > b for a, b in zip(inferior, superior)):
            raise ValueError("minimo não pode ser maior que maximo em nenhum eixo")
        encontrados: list[Ponto] = []
        pendentes = [(self._raiz, 0)]
        while pendentes:
            no, eixo = pendentes.pop()
            if no is None:
                continue
            if all(a <= v <= b for a, v, b in zip(inferior, no.ponto, superior)):
                encontrados.append(no.ponto)
            proximo_eixo = (eixo + 1) % self._dimensoes
            if inferior[eixo] < no.ponto[eixo]:
                pendentes.append((no.esquerda, proximo_eixo))
            if superior[eixo] >= no.ponto[eixo]:
                pendentes.append((no.direita, proximo_eixo))
        return encontrados
