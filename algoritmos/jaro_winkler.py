"""Similaridade de Jaro-Winkler.

Mede o quanto dois textos curtos se parecem, de 0.0 (nada em comum) a 1.0
(iguais). É muito usada para comparar nomes de pessoas e achar cadastros
duplicados.

A similaridade de Jaro considera correspondentes os caracteres iguais que
estão em posições próximas nos dois textos, e desconta os que aparecem em
ordem trocada (transposições). Winkler acrescentou um bônus para textos com
o mesmo começo, já que erros de digitação são mais raros nas primeiras letras.

Complexidade: O(n * m) de tempo no pior caso, O(n + m) de memória, em que
n e m são os tamanhos dos textos.
"""

TAMANHO_MAXIMO_PREFIXO = 4


def similaridade_jaro(primeiro: str, segundo: str) -> float:
    """Retorna a similaridade de Jaro entre os dois textos, de 0.0 a 1.0.

    Maiúsculas e minúsculas são tratadas como caracteres diferentes.

    >>> round(similaridade_jaro("MARTHA", "MARHTA"), 4)
    0.9444
    >>> similaridade_jaro("abc", "xyz")
    0.0
    """
    if primeiro == segundo:
        return 1.0
    if not primeiro or not segundo:
        return 0.0

    # Distância máxima entre as posições de dois caracteres correspondentes.
    janela = max(max(len(primeiro), len(segundo)) // 2 - 1, 0)
    usados = [False] * len(segundo)
    correspondentes_primeiro = []

    for i, caractere in enumerate(primeiro):
        inicio = max(0, i - janela)
        fim = min(len(segundo), i + janela + 1)
        for j in range(inicio, fim):
            if not usados[j] and segundo[j] == caractere:
                usados[j] = True
                correspondentes_primeiro.append(caractere)
                break

    total = len(correspondentes_primeiro)
    if total == 0:
        return 0.0

    correspondentes_segundo = [
        caractere for caractere, usado in zip(segundo, usados) if usado
    ]
    fora_de_ordem = sum(
        a != b for a, b in zip(correspondentes_primeiro, correspondentes_segundo)
    )
    transposicoes = fora_de_ordem / 2

    return (
        total / len(primeiro)
        + total / len(segundo)
        + (total - transposicoes) / total
    ) / 3


def similaridade_jaro_winkler(
    primeiro: str, segundo: str, peso_prefixo: float = 0.1
) -> float:
    """Retorna a similaridade de Jaro com bônus pelo prefixo em comum.

    O prefixo conta no máximo 4 caracteres. ``peso_prefixo`` deve estar entre
    0 e 0.25, para que o resultado nunca passe de 1.0.

    >>> round(similaridade_jaro_winkler("MARTHA", "MARHTA"), 4)
    0.9611
    >>> round(similaridade_jaro_winkler("DIXON", "DICKSONX"), 4)
    0.8133
    >>> similaridade_jaro_winkler("casa", "casa")
    1.0
    """
    if not 0 <= peso_prefixo <= 0.25:
        raise ValueError("peso_prefixo deve estar entre 0 e 0.25")

    jaro = similaridade_jaro(primeiro, segundo)
    prefixo = 0
    for a, b in zip(primeiro[:TAMANHO_MAXIMO_PREFIXO], segundo):
        if a != b:
            break
        prefixo += 1
    return jaro + prefixo * peso_prefixo * (1 - jaro)
