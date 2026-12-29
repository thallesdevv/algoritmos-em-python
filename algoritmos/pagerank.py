"""PageRank.

Mede a importância de cada vértice de um grafo dirigido a partir das ligações
que ele recebe. Foi criado para ordenar páginas da web: uma página é importante
quando é citada por outras páginas importantes.

A ideia é imaginar um navegador que anda ao acaso pelo grafo. A cada passo, com
probabilidade d (o amortecimento), ele segue uma das saídas do vértice atual,
todas com a mesma chance. Com probabilidade 1 - d, ele salta para um vértice
qualquer. A importância de um vértice é a fração do tempo que o navegador passa
nele depois de muitos passos.

Para calcular isso, todos os vértices começam com a mesma importância e, a cada
iteração, cada um divide a sua entre os vizinhos:

    novo(v) = (1 - d) / V + d * (soma de atual(u) / saidas(u) para cada u -> v)

Um vértice sem saídas faria a importância dele sumir. Por isso, ele é tratado
como se apontasse para todos os vértices, e a soma total continua sendo 1. O
processo para quando a mudança total entre duas iterações é pequena o bastante.
Como essa mudança encolhe pelo menos pelo fator d a cada passo, a convergência é
garantida para d < 1, mas fica lenta quando d se aproxima de 1.

O grafo é um dicionário em que cada vértice aponta para a coleção de seus
vizinhos. Um vértice que aparece apenas como vizinho, sem chave própria, é
tratado como um vértice sem saídas. Arestas repetidas contam uma única vez.

Complexidade: O(k * (V + A)) de tempo e O(V + A) de memória, sendo V o número de
vértices, A o número de arestas e k o número de iterações.
"""

from collections.abc import Collection, Hashable, Mapping
from typing import TypeVar

V = TypeVar("V", bound=Hashable)


def _completar_grafo(grafo: Mapping[V, Collection[V]]) -> dict[V, list[V]]:
    """Retorna uma cópia sem arestas repetidas em que todo vértice tem chave.

    >>> _completar_grafo({"a": ["b", "b"]})
    {'a': ['b'], 'b': []}
    >>> _completar_grafo({})
    {}
    """
    # dict.fromkeys remove as repetições e mantém a ordem.
    completo = {vertice: list(dict.fromkeys(saidas)) for vertice, saidas in grafo.items()}
    for saidas in list(completo.values()):
        for vizinho in saidas:
            completo.setdefault(vizinho, [])
    return completo


def pagerank(
    grafo: Mapping[V, Collection[V]],
    amortecimento: float = 0.85,
    tolerancia: float = 1e-10,
    max_iteracoes: int = 1000,
) -> dict[V, float]:
    """Retorna a importância de cada vértice; a soma de todas é 1.

    Lança ``ValueError`` se ``amortecimento`` não estiver em [0, 1), se
    ``tolerancia`` ou ``max_iteracoes`` não forem positivos ou se o cálculo não
    convergir em ``max_iteracoes``.

    >>> notas = pagerank({"a": ["c"], "b": ["c"], "c": ["a"]})
    >>> {vertice: round(nota, 3) for vertice, nota in notas.items()}
    {'a': 0.464, 'b': 0.05, 'c': 0.486}
    >>> pagerank({1: [2], 2: [1]})
    {1: 0.5, 2: 0.5}
    >>> pagerank({})
    {}
    """
    if not 0 <= amortecimento < 1:
        raise ValueError("o amortecimento deve estar no intervalo [0, 1)")
    if not tolerancia > 0:
        raise ValueError("a tolerância deve ser positiva")
    if max_iteracoes < 1:
        raise ValueError("o número máximo de iterações deve ser positivo")

    completo = _completar_grafo(grafo)
    if not completo:
        return {}

    total = len(completo)
    notas = {vertice: 1 / total for vertice in completo}
    for _ in range(max_iteracoes):
        # A importância dos vértices sem saídas é repartida entre todos.
        sem_saida = sum(notas[vertice] for vertice, saidas in completo.items() if not saidas)
        base = (1 - amortecimento + amortecimento * sem_saida) / total
        novas = {vertice: base for vertice in completo}
        for vertice, saidas in completo.items():
            if saidas:
                parcela = amortecimento * notas[vertice] / len(saidas)
                for vizinho in saidas:
                    novas[vizinho] += parcela
        mudanca = sum(abs(novas[vertice] - notas[vertice]) for vertice in completo)
        notas = novas
        if mudanca < tolerancia:
            return notas
    raise ValueError(f"o cálculo não convergiu em {max_iteracoes} iterações")
