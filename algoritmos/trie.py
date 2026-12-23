"""Trie (árvore de prefixos).

Guarda um conjunto de palavras numa árvore em que cada aresta é um caractere.
Palavras com o mesmo começo compartilham o mesmo caminho a partir da raiz, e
uma marca em cada nó diz se ali termina uma palavra. Assim, achar todas as
palavras com certo prefixo é descer até o nó do prefixo e percorrer o que há
abaixo dele, como faz um recurso de autocompletar.

Maiúsculas, minúsculas e acentos são diferenciados: "Ana" e "ana" são palavras
distintas.

Complexidade: O(m) de tempo para inserir, buscar, remover ou testar um prefixo
de m caracteres, sem depender de quantas palavras há na trie. Listar palavras
exige visitar todos os nós abaixo do prefixo. A memória é O(n), em que n é a
soma dos tamanhos das palavras, e menor quanto mais prefixos em comum houver.
"""

from collections.abc import Iterable, Iterator


class _No:
    """Nó da trie: os filhos por caractere e a marca de fim de palavra.

    >>> _No().filhos
    {}
    >>> _No().fim_de_palavra
    False
    """

    __slots__ = ("filhos", "fim_de_palavra")

    def __init__(self) -> None:
        self.filhos: dict[str, _No] = {}
        self.fim_de_palavra = False


class Trie:
    """Conjunto de palavras com busca por prefixo, iniciado com ``palavras``.

    >>> trie = Trie(["casa", "caso", "bola"])
    >>> "casa" in trie
    True
    >>> trie.com_prefixo("cas")
    ['casa', 'caso']
    """

    def __init__(self, palavras: Iterable[str] = ()) -> None:
        self._raiz = _No()
        self._tamanho = 0
        for palavra in palavras:
            self.inserir(palavra)

    def inserir(self, palavra: str) -> bool:
        """Insere ``palavra`` e indica se ela foi inserida.

        Retorna ``False``, sem alterar a trie, se a palavra já existir. Lança
        ``ValueError`` se ela for vazia.

        >>> trie = Trie()
        >>> trie.inserir("sol")
        True
        >>> trie.inserir("sol")
        False
        >>> trie.inserir("")
        Traceback (most recent call last):
            ...
        ValueError: a palavra não pode ser vazia
        """
        if not palavra:
            raise ValueError("a palavra não pode ser vazia")
        atual = self._raiz
        for caractere in palavra:
            if caractere not in atual.filhos:
                atual.filhos[caractere] = _No()
            atual = atual.filhos[caractere]
        if atual.fim_de_palavra:
            return False
        atual.fim_de_palavra = True
        self._tamanho += 1
        return True

    def remover(self, palavra: str) -> None:
        """Remove ``palavra`` e os nós que só existiam por causa dela.

        Lança ``ValueError`` se a palavra não estiver na trie.

        >>> trie = Trie(["mar", "maré"])
        >>> trie.remover("maré")
        >>> trie
        Trie(['mar'])
        >>> trie.remover("ma")
        Traceback (most recent call last):
            ...
        ValueError: palavra não encontrada: 'ma'
        """
        if palavra not in self:
            raise ValueError(f"palavra não encontrada: {palavra!r}")
        caminho = []
        atual = self._raiz
        for caractere in palavra:
            caminho.append((atual, caractere))
            atual = atual.filhos[caractere]
        atual.fim_de_palavra = False
        self._tamanho -= 1
        for pai, caractere in reversed(caminho):
            filho = pai.filhos[caractere]
            if filho.filhos or filho.fim_de_palavra:
                break
            del pai.filhos[caractere]

    def tem_prefixo(self, prefixo: str) -> bool:
        """Indica se alguma palavra começa com ``prefixo``.

        O prefixo vazio é começo de qualquer palavra, então só não é
        encontrado numa trie vazia.

        >>> Trie(["casa"]).tem_prefixo("ca")
        True
        >>> Trie(["casa"]).tem_prefixo("as")
        False
        """
        return self._tamanho > 0 and self._descer(prefixo) is not None

    def com_prefixo(self, prefixo: str) -> list[str]:
        """Retorna, em ordem alfabética, as palavras que começam com ``prefixo``.

        A ordem é a dos códigos Unicode: maiúsculas vêm antes de minúsculas, e
        letras acentuadas, depois das demais.

        >>> Trie(["pato", "pa", "pote"]).com_prefixo("pa")
        ['pa', 'pato']
        >>> Trie(["pato"]).com_prefixo("x")
        []
        """
        return list(self._percorrer(prefixo))

    def _descer(self, prefixo: str) -> _No | None:
        """Retorna o nó ao fim de ``prefixo``, ou ``None`` se não houver.

        >>> Trie(["oi"])._descer("oi").fim_de_palavra
        True
        >>> Trie(["oi"])._descer("ola") is None
        True
        """
        atual = self._raiz
        for caractere in prefixo:
            if caractere not in atual.filhos:
                return None
            atual = atual.filhos[caractere]
        return atual

    def _percorrer(self, prefixo: str) -> Iterator[str]:
        """Gera em ordem as palavras com ``prefixo``, em profundidade.

        Usa uma pilha explícita, para que palavras muito longas não esbarrem no
        limite de recursão do Python.

        >>> list(Trie(["b", "ab", "a"])._percorrer(""))
        ['a', 'ab', 'b']
        >>> list(Trie(["b", "ab", "a"])._percorrer("c"))
        []
        """
        inicio = self._descer(prefixo)
        pendentes = [] if inicio is None else [(prefixo, inicio)]
        while pendentes:
            texto, no = pendentes.pop()
            if no.fim_de_palavra:
                yield texto
            # Em ordem inversa, para que o menor caractere saia antes da pilha.
            for caractere in sorted(no.filhos, reverse=True):
                pendentes.append((texto + caractere, no.filhos[caractere]))

    def __contains__(self, palavra: str) -> bool:
        """Indica se ``palavra``, inteira, está na trie.

        >>> "casa" in Trie(["casa"])
        True
        >>> "cas" in Trie(["casa"])
        False
        """
        no = self._descer(palavra)
        return no is not None and no.fim_de_palavra

    def __len__(self) -> int:
        """Retorna a quantidade de palavras.

        >>> len(Trie())
        0
        >>> len(Trie(["um", "dois", "um"]))
        2
        """
        return self._tamanho

    def __iter__(self) -> Iterator[str]:
        """Percorre as palavras em ordem alfabética.

        >>> list(Trie(["uva", "kiwi"]))
        ['kiwi', 'uva']
        >>> list(Trie())
        []
        """
        return self._percorrer("")

    def __repr__(self) -> str:
        """Mostra as palavras em ordem alfabética.

        >>> Trie(["b", "a"])
        Trie(['a', 'b'])
        >>> Trie()
        Trie([])
        """
        return f"Trie({list(self)!r})"
