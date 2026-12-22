"""Verificação de palíndromo.

Um palíndromo é uma sequência que se lê da mesma forma nos dois sentidos, como
"arara". Dois índices partem das pontas e andam em direção ao centro: se algum
par de caracteres for diferente, a resposta já é negativa e a busca para.

Este módulo traz duas versões:

- eh_palindromo: compara o texto exatamente como foi recebido.
- eh_frase_palindroma: ignora maiúsculas, acentos, espaços e pontuação, como se
  costuma fazer com frases.

Complexidade, para um texto de n caracteres:

- eh_palindromo: O(n) de tempo, O(1) de memória.
- eh_frase_palindroma: O(n) de tempo, O(n) de memória, por causa da cópia
  normalizada do texto.
"""

import unicodedata


def eh_palindromo(texto: str) -> bool:
    """Indica se ``texto`` é igual ao seu inverso, caractere por caractere.

    O texto vazio e o de um só caractere são palíndromos.

    >>> eh_palindromo("arara")
    True
    >>> eh_palindromo("banana")
    False
    >>> eh_palindromo("Arara")
    False
    """
    inicio, fim = 0, len(texto) - 1
    while inicio < fim:
        if texto[inicio] != texto[fim]:
            return False
        inicio += 1
        fim -= 1
    return True


def eh_frase_palindroma(frase: str) -> bool:
    """Indica se ``frase`` é um palíndromo considerando só letras e dígitos.

    Levanta ``ValueError`` se não houver nenhuma letra ou dígito para comparar.

    >>> eh_frase_palindroma("Socorram-me, subi no ônibus em Marrocos!")
    True
    >>> eh_frase_palindroma("A cara rajada da jararaca")
    True
    >>> eh_frase_palindroma("Algoritmos em Python")
    False
    """
    # A forma NFD separa cada letra do seu acento ("ô" vira "o" + "^"). Como o
    # acento isolado não é alfanumérico, o filtro abaixo o descarta.
    decomposta = unicodedata.normalize("NFD", frase.casefold())
    relevantes = "".join(c for c in decomposta if c.isalnum())
    if not relevantes:
        raise ValueError("a frase deve ter ao menos uma letra ou dígito")
    return eh_palindromo(relevantes)
