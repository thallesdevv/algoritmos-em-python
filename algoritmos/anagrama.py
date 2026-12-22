"""Verificação de anagrama.

Dois textos são anagramas quando usam exatamente os mesmos caracteres, nas
mesmas quantidades, em qualquer ordem, como "amor" e "roma". Em vez de ordenar
os dois textos e comparar, o que custaria O(n log n), basta contar: cada
caractere do primeiro texto soma um no seu contador e cada caractere do segundo
desconta um. Se faltar saldo para algum desconto, os textos não são anagramas.

Este módulo traz duas versões:

- sao_anagramas: compara os textos exatamente como foram recebidos.
- sao_frases_anagramas: ignora maiúsculas, acentos, espaços e pontuação, como
  se costuma fazer com frases.

Complexidade, para textos de n caracteres com k caracteres distintos:

- sao_anagramas: O(n) de tempo, O(k) de memória.
- sao_frases_anagramas: O(n) de tempo, O(n) de memória, por causa das cópias
  normalizadas dos textos.
"""

import unicodedata


def sao_anagramas(primeiro: str, segundo: str) -> bool:
    """Indica se os textos têm os mesmos caracteres nas mesmas quantidades.

    Um texto é considerado anagrama de si mesmo, inclusive o texto vazio.

    >>> sao_anagramas("amor", "roma")
    True
    >>> sao_anagramas("casa", "saco")
    False
    >>> sao_anagramas("Amor", "roma")
    False
    """
    if len(primeiro) != len(segundo):
        return False

    saldo: dict[str, int] = {}
    for caractere in primeiro:
        saldo[caractere] = saldo.get(caractere, 0) + 1

    for caractere in segundo:
        if saldo.get(caractere, 0) == 0:
            return False
        saldo[caractere] -= 1

    # Os tamanhos são iguais e nenhum desconto falhou: todo saldo é zero.
    return True


def sao_frases_anagramas(primeira: str, segunda: str) -> bool:
    """Indica se as frases são anagramas considerando só letras e dígitos.

    Levanta ``ValueError`` se alguma das frases não tiver letra nem dígito.

    >>> sao_frases_anagramas("América", "Iracema")
    True
    >>> sao_frases_anagramas("Pedro", "Poder!")
    True
    >>> sao_frases_anagramas("Algoritmos", "Python")
    False
    """
    return sao_anagramas(_normalizar(primeira), _normalizar(segunda))


def _normalizar(frase: str) -> str:
    """Retorna só as letras e os dígitos de ``frase``, minúsculos e sem acento.

    >>> _normalizar("Olá, Mundo!")
    'olamundo'
    >>> _normalizar("Ação 10")
    'acao10'
    """
    # A forma NFD separa cada letra do seu acento, e o acento isolado não é
    # alfanumérico, então o filtro abaixo o descarta.
    decomposta = unicodedata.normalize("NFD", frase.casefold())
    relevantes = "".join(c for c in decomposta if c.isalnum())
    if not relevantes:
        raise ValueError("a frase deve ter ao menos uma letra ou dígito")
    return relevantes
