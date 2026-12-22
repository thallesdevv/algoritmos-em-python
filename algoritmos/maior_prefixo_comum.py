"""Maior prefixo comum.

Encontra o maior trecho inicial compartilhado por todos os textos de uma
sequência. A comparação é vertical: verifica o primeiro caractere de todos os
textos, depois o segundo, e assim por diante, parando na primeira diferença ou
no fim do texto mais curto.

Complexidade: O(n * m) de tempo, em que n é a quantidade de textos e m é o
tamanho do menor deles. O(m) de memória, usada apenas pelo prefixo retornado.
"""

from collections.abc import Sequence


def maior_prefixo_comum(textos: Sequence[str]) -> str:
    """Retorna o maior prefixo comum a todos os ``textos``.

    Diferencia maiúsculas de minúsculas. Retorna um texto vazio se não houver
    prefixo comum ou se a sequência estiver vazia. Lança ``ValueError`` se
    receber um texto solto em vez de uma sequência, ou algum item que não seja
    texto.

    >>> maior_prefixo_comum(["flor", "floresta", "florista"])
    'flor'
    >>> maior_prefixo_comum(["casa", "carro", "cavalo"])
    'ca'
    >>> maior_prefixo_comum(["sol", "lua"])
    ''
    """
    if isinstance(textos, str):
        raise ValueError("informe uma sequência de textos, não um único texto")
    if any(not isinstance(texto, str) for texto in textos):
        raise ValueError("todos os itens devem ser textos")
    if not textos:
        return ""

    referencia = textos[0]
    for posicao, caractere in enumerate(referencia):
        for texto in textos[1:]:
            if posicao == len(texto) or texto[posicao] != caractere:
                return referencia[:posicao]
    return referencia
