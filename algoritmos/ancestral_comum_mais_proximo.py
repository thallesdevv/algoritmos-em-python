"""Ancestral comum mais próximo (LCA, de *lowest common ancestor*).

Numa árvore enraizada, o ancestral comum mais próximo de dois nós é o nó mais
profundo que tem ambos como descendentes (um nó conta como descendente de si
mesmo). Serve, por exemplo, para medir distâncias numa árvore.

A técnica usada é a dos saltos binários (*binary lifting*). Para cada nó,
guarda-se o ancestral que está 1, 2, 4, 8... níveis acima; o ancestral 2^k
níveis acima é o ancestral 2^(k-1) do ancestral 2^(k-1). Numa consulta:

1. o nó mais fundo sobe até a profundidade do outro, somando potências de 2;
2. se os dois coincidirem, esse nó é a resposta;
3. senão, ambos sobem juntos, do maior salto para o menor, sempre que o salto
   não os faça coincidir. No fim, o pai deles é a resposta.

Complexidade: O(n log n) de tempo e memória para preparar a árvore e
O(log n) de tempo por consulta, com n nós.
"""

from collections.abc import Hashable, Mapping, Sequence


class AncestralComum:
    """Responde consultas de ancestral comum numa árvore enraizada fixa.

    ``arvore`` associa cada nó à lista de seus filhos; as folhas podem ser
    omitidas das chaves. Lança ``ValueError`` se a estrutura não for uma árvore
    alcançável a partir de ``raiz``.

    >>> familia = {"a": ["b", "c"], "b": ["d", "e"], "e": ["f"]}
    >>> lca = AncestralComum(familia, "a")
    >>> lca.consultar("d", "f")
    'b'
    >>> lca.consultar("d", "c")
    'a'
    >>> lca.distancia("d", "f")
    3
    """

    def __init__(
        self, arvore: Mapping[Hashable, Sequence[Hashable]], raiz: Hashable
    ) -> None:
        self._profundidade: dict[Hashable, int] = {raiz: 0}
        # A raiz é tratada como pai de si mesma, então saltos longos param nela.
        pais: dict[Hashable, Hashable] = {raiz: raiz}
        pendentes = [raiz]
        while pendentes:
            no = pendentes.pop()
            for filho in arvore.get(no, ()):
                if filho in pais:
                    raise ValueError(f"não é uma árvore: {filho!r} é alcançado duas vezes")
                pais[filho] = no
                self._profundidade[filho] = self._profundidade[no] + 1
                pendentes.append(filho)

        for no in arvore:
            if no not in pais:
                raise ValueError(f"nó inalcançável a partir da raiz: {no!r}")

        # _saltos[k][no] é o ancestral de no que está 2^k níveis acima.
        self._saltos = [pais]
        altura = max(self._profundidade.values())
        for _ in range(1, altura.bit_length()):
            anterior = self._saltos[-1]
            self._saltos.append({no: anterior[anterior[no]] for no in pais})

    def consultar(self, u: Hashable, v: Hashable) -> Hashable:
        """Retorna o ancestral comum mais próximo de ``u`` e ``v``.

        >>> lca = AncestralComum({1: [2], 2: [3]}, 1)
        >>> lca.consultar(3, 2)
        2
        >>> lca.consultar(3, 9)
        Traceback (most recent call last):
            ...
        ValueError: nó inexistente: 9
        """
        for no in (u, v):
            if no not in self._profundidade:
                raise ValueError(f"nó inexistente: {no!r}")

        if self._profundidade[u] < self._profundidade[v]:
            u, v = v, u
        diferenca = self._profundidade[u] - self._profundidade[v]
        for k, salto in enumerate(self._saltos):
            if diferenca >> k & 1:
                u = salto[u]
        if u == v:
            return u

        for salto in reversed(self._saltos):
            if salto[u] != salto[v]:
                u, v = salto[u], salto[v]
        return self._saltos[0][u]

    def distancia(self, u: Hashable, v: Hashable) -> int:
        """Retorna o número de arestas no caminho entre ``u`` e ``v``.

        >>> lca = AncestralComum({1: [2, 3], 3: [4]}, 1)
        >>> lca.distancia(2, 4)
        3
        >>> lca.distancia(4, 4)
        0
        """
        ancestral = self.consultar(u, v)
        return (
            self._profundidade[u]
            + self._profundidade[v]
            - 2 * self._profundidade[ancestral]
        )
