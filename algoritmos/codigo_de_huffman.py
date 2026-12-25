"""Código de Huffman.

Comprime dados sem perda dando códigos binários curtos aos símbolos frequentes
e códigos longos aos raros. O algoritmo é guloso: começa com uma folha para cada
símbolo e, a cada passo, junta as duas árvores de menor frequência, até sobrar
uma só. O caminho da raiz até a folha dá o código do símbolo: 0 ao descer para a
esquerda, 1 ao descer para a direita.

Como os símbolos ficam só nas folhas, nenhum código é prefixo de outro. Por isso
os bits podem ser decodificados sem separadores. Entre os códigos de prefixo que
tratam cada símbolo separadamente, o de Huffman gera o menor total de bits.

Os bits são representados aqui por uma string de "0" e "1", para facilitar a
leitura. Um compressor real os agruparia em bytes e guardaria também a tabela.

Complexidade: O(n + k log k) de tempo para contar os n símbolos do texto e montar
a árvore com k símbolos distintos, mais o tamanho da saída ao codificar. A árvore
ocupa O(k) de memória; a tabela de códigos, O(k^2) no pior caso.
"""

import heapq
from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class No:
    """Nó da árvore: uma folha tem ``simbolo``, um nó interno tem dois filhos."""

    simbolo: str | None = None
    esquerda: "No | None" = None
    direita: "No | None" = None


def montar_arvore(frequencias: Mapping[str, int]) -> No | None:
    """Monta a árvore de Huffman, ou retorna None se não houver símbolos.

    Empates são resolvidos pela ordem de criação dos nós, então a mesma entrada
    sempre gera a mesma árvore.

    >>> arvore = montar_arvore({"a": 3, "b": 1})
    >>> arvore.esquerda.simbolo, arvore.direita.simbolo
    ('b', 'a')
    >>> montar_arvore({}) is None
    True
    """
    if any(frequencia <= 0 for frequencia in frequencias.values()):
        raise ValueError("as frequências precisam ser positivas")

    # O segundo campo desempata e evita que o heap tente comparar nós.
    heap = [
        (frequencia, ordem, No(simbolo))
        for ordem, (simbolo, frequencia) in enumerate(frequencias.items())
    ]
    heapq.heapify(heap)
    proxima_ordem = len(heap)

    while len(heap) > 1:
        frequencia_a, _, menor = heapq.heappop(heap)
        frequencia_b, _, segundo_menor = heapq.heappop(heap)
        pai = No(esquerda=menor, direita=segundo_menor)
        heapq.heappush(heap, (frequencia_a + frequencia_b, proxima_ordem, pai))
        proxima_ordem += 1

    return heap[0][2] if heap else None


def gerar_codigos(frequencias: Mapping[str, int]) -> dict[str, str]:
    """Retorna o código binário de cada símbolo.

    Com um único símbolo, a raiz já é a folha e o caminho seria vazio. Nesse caso
    o símbolo recebe o código "0", para que as repetições não se percam.

    >>> gerar_codigos({"a": 5, "b": 2, "c": 1})
    {'c': '00', 'b': '01', 'a': '1'}
    >>> gerar_codigos({"a": 4})
    {'a': '0'}
    """
    raiz = montar_arvore(frequencias)
    if raiz is None:
        return {}
    if raiz.simbolo is not None:
        return {raiz.simbolo: "0"}

    codigos = {}
    pilha = [(raiz, "")]
    while pilha:
        no, caminho = pilha.pop()
        if no.simbolo is not None:
            codigos[no.simbolo] = caminho
        else:
            pilha.append((no.direita, caminho + "1"))
            pilha.append((no.esquerda, caminho + "0"))
    return codigos


def codificar(texto: str) -> tuple[str, dict[str, str]]:
    """Retorna os bits de ``texto`` e a tabela de códigos usada.

    >>> codificar("aab")
    ('110', {'b': '0', 'a': '1'})
    >>> codificar("")
    ('', {})
    """
    codigos = gerar_codigos(Counter(texto))
    return "".join(codigos[simbolo] for simbolo in texto), codigos


def decodificar(bits: str, codigos: Mapping[str, str]) -> str:
    """Desfaz ``codificar`` usando a mesma tabela de códigos.

    >>> decodificar("110", {"b": "0", "a": "1"})
    'aab'
    >>> decodificar("1", {"a": "0", "b": "10", "c": "11"})
    Traceback (most recent call last):
        ...
    ValueError: os bits terminam no meio de um código
    """
    simbolos = {codigo: simbolo for simbolo, codigo in codigos.items()}
    maior_codigo = max(map(len, simbolos), default=0)
    resultado = []
    inicio = 0
    for fim, bit in enumerate(bits, start=1):
        if bit not in "01":
            raise ValueError(f"bit inválido: {bit!r}")
        codigo = bits[inicio:fim]
        if codigo in simbolos:
            resultado.append(simbolos[codigo])
            inicio = fim
        elif len(codigo) >= maior_codigo:
            raise ValueError(f"código desconhecido: {codigo!r}")
    if inicio != len(bits):
        raise ValueError("os bits terminam no meio de um código")
    return "".join(resultado)
