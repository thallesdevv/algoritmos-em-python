"""Busca de vários padrões (Aho-Corasick).

Encontra todas as ocorrências de vários padrões lendo o texto uma única vez.
Os padrões são guardados numa trie em que cada nó tem também um link de falha:
ele aponta para o nó do maior sufixo próprio do trecho lido que ainda é prefixo
de algum padrão. Quando o próximo caractere não continua o caminho atual, a
busca segue esse link em vez de voltar no texto, como o KMP faz com um padrão.

Um segundo link, o de saída, leva direto ao próximo nó da cadeia de falhas em
que um padrão termina, para não visitar nós que não produzem resultado.

Complexidade, com n = tamanho do texto, m = soma dos tamanhos dos padrões e
z = quantidade de ocorrências: O(m) para montar o autômato e O(n + z) para
buscar. O(m) de memória, fora a lista de resultados.
"""

from collections import deque
from collections.abc import Iterable

RAIZ = 0


class AhoCorasick:
    """Autômato que busca um conjunto fixo de padrões em qualquer texto.

    Padrões repetidos contam uma vez só. Lança ``ValueError`` se não houver
    padrões ou se algum deles for vazio.

    >>> automato = AhoCorasick(["ele", "dele", "eles"])
    >>> automato.buscar("deles")
    [(0, 'dele'), (1, 'ele'), (1, 'eles')]
    >>> automato.buscar("nada")
    []
    """

    def __init__(self, padroes: Iterable[str]) -> None:
        # Cada nó é um índice, e as listas abaixo guardam os dados dele.
        self._filhos: list[dict[str, int]] = [{}]
        self._falha: list[int] = [RAIZ]
        self._saida: list[int] = [RAIZ]
        self._padrao: list[str | None] = [None]

        for padrao in padroes:
            self._inserir(padrao)
        if len(self._filhos) == 1:
            raise ValueError("informe pelo menos um padrão")
        self._ligar_falhas()

    def _inserir(self, padrao: str) -> None:
        """Acrescenta um padrão à trie."""
        if not padrao:
            raise ValueError("os padrões não podem ser vazios")
        no = RAIZ
        for caractere in padrao:
            if caractere not in self._filhos[no]:
                self._filhos[no][caractere] = len(self._filhos)
                self._filhos.append({})
                self._falha.append(RAIZ)
                self._saida.append(RAIZ)
                self._padrao.append(None)
            no = self._filhos[no][caractere]
        self._padrao[no] = padrao

    def _ligar_falhas(self) -> None:
        """Calcula os links em largura: a falha é sempre um nó mais raso."""
        fila = deque(self._filhos[RAIZ].values())
        while fila:
            no = fila.popleft()
            for caractere, filho in self._filhos[no].items():
                falha = self._avancar(self._falha[no], caractere)
                self._falha[filho] = falha
                if self._padrao[falha] is not None:
                    self._saida[filho] = falha
                else:
                    self._saida[filho] = self._saida[falha]
                fila.append(filho)

    def _avancar(self, no: int, caractere: str) -> int:
        """Retorna o nó alcançado ao ler ``caractere`` a partir de ``no``."""
        while no != RAIZ and caractere not in self._filhos[no]:
            no = self._falha[no]
        return self._filhos[no].get(caractere, RAIZ)

    def buscar(self, texto: str) -> list[tuple[int, str]]:
        """Retorna os pares (índice inicial, padrão), inclusive sobrepostos.

        A ordem é a de término no texto; entre os que terminam juntos, o padrão
        mais longo vem primeiro.

        >>> AhoCorasick(["a", "aa"]).buscar("aaa")
        [(0, 'a'), (0, 'aa'), (1, 'a'), (1, 'aa'), (2, 'a')]
        >>> AhoCorasick(["sol", "lua"]).buscar("lua e sol")
        [(0, 'lua'), (6, 'sol')]
        """
        ocorrencias = []
        no = RAIZ
        for i, caractere in enumerate(texto):
            no = self._avancar(no, caractere)
            atual = no if self._padrao[no] is not None else self._saida[no]
            while atual != RAIZ:
                padrao = self._padrao[atual]
                ocorrencias.append((i - len(padrao) + 1, padrao))
                atual = self._saida[atual]
        return ocorrencias


def buscar_padroes(texto: str, padroes: Iterable[str]) -> dict[str, list[int]]:
    """Retorna, para cada padrão, os índices em que ele começa no texto.

    >>> buscar_padroes("banana", ["ana", "na", "uva"])
    {'ana': [1, 3], 'na': [2, 4], 'uva': []}
    >>> buscar_padroes("", ["a"])
    {'a': []}
    """
    posicoes: dict[str, list[int]] = {padrao: [] for padrao in padroes}
    for inicio, padrao in AhoCorasick(posicoes).buscar(texto):
        posicoes[padrao].append(inicio)
    return posicoes
