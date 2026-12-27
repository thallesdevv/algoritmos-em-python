"""Codificação fonética Soundex.

Transforma um nome num código de uma letra e três dígitos, de modo que nomes
com pronúncia parecida em inglês recebam o mesmo código. A primeira letra é
mantida e as consoantes seguintes viram dígitos, agrupadas pelo som:

- 1: B, F, P, V
- 2: C, G, J, K, Q, S, X, Z
- 3: D, T
- 4: L
- 5: M, N
- 6: R

Consoantes vizinhas de mesmo dígito contam uma vez só, mesmo com H ou W entre
elas. Uma vogal (ou Y) entre as duas faz a segunda contar de novo. O código é
completado com zeros ou cortado para ter sempre quatro caracteres.

Esta é a variante americana, usada nos censos dos Estados Unidos.

Complexidade: O(n) de tempo e O(n) de memória, por causa da cópia normalizada
do texto, sendo n o tamanho do nome.
"""

import unicodedata

TAMANHO_DO_CODIGO = 4
SEPARADORES = " -'’"
GRUPOS = {
    "BFPV": "1",
    "CGJKQSXZ": "2",
    "DT": "3",
    "L": "4",
    "MN": "5",
    "R": "6",
}
DIGITOS = {letra: digito for letras, digito in GRUPOS.items() for letra in letras}


def _normalizar(nome: str) -> str:
    """Retorna só as letras de ``nome``, em maiúsculas e sem acentos.

    >>> _normalizar("João")
    'JOAO'
    >>> _normalizar("d'Ávila")
    'DAVILA'
    """
    letras = []
    for caractere in unicodedata.normalize("NFD", nome).upper():
        if "A" <= caractere <= "Z":
            letras.append(caractere)
        elif caractere not in SEPARADORES and not unicodedata.combining(caractere):
            raise ValueError(f"caractere inválido no nome: {caractere!r}")
    if not letras:
        raise ValueError("o nome precisa ter pelo menos uma letra")
    return "".join(letras)


def soundex(nome: str) -> str:
    """Retorna o código Soundex de ``nome``.

    Acentos, espaços, hifens e apóstrofos são ignorados. Levanta ``ValueError``
    se não houver letras ou se houver outros caracteres, como dígitos.

    >>> soundex("Robert")
    'R163'
    >>> soundex("Rupert")
    'R163'
    >>> soundex("Ashcraft")
    'A261'
    """
    letras = _normalizar(nome)
    codigo = letras[0]
    ultimo_digito = DIGITOS.get(letras[0], "")
    for letra in letras[1:]:
        if letra in "HW":
            continue
        digito = DIGITOS.get(letra, "")
        if digito and digito != ultimo_digito:
            codigo += digito
            if len(codigo) == TAMANHO_DO_CODIGO:
                break
        ultimo_digito = digito
    return codigo.ljust(TAMANHO_DO_CODIGO, "0")


def soam_parecido(primeiro: str, segundo: str) -> bool:
    """Indica se os dois nomes têm o mesmo código Soundex.

    >>> soam_parecido("Smith", "Smyth")
    True
    >>> soam_parecido("Smith", "Jones")
    False
    """
    return soundex(primeiro) == soundex(segundo)
