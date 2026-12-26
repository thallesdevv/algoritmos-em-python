import unittest
from itertools import product

from algoritmos.manacher import (
    contar_substrings_palindromas,
    maior_substring_palindroma,
    raios_palindromos,
)


def palindromos_por_forca_bruta(texto):
    """Lista todas as substrings palíndromas, da esquerda para a direita."""
    return [
        texto[i:j]
        for i in range(len(texto))
        for j in range(i + 1, len(texto) + 1)
        if texto[i:j] == texto[i:j][::-1]
    ]


class TestManacher(unittest.TestCase):
    def test_tamanho_impar(self):
        self.assertEqual(maior_substring_palindroma("xxarara!"), "arara")

    def test_tamanho_par(self):
        self.assertEqual(maior_substring_palindroma("xabbay"), "abba")

    def test_texto_vazio(self):
        self.assertEqual(raios_palindromos(""), [0])
        self.assertEqual(maior_substring_palindroma(""), "")
        self.assertEqual(contar_substrings_palindromas(""), 0)

    def test_um_caractere(self):
        self.assertEqual(maior_substring_palindroma("a"), "a")
        self.assertEqual(contar_substrings_palindromas("a"), 1)

    def test_texto_inteiro_palindromo(self):
        self.assertEqual(maior_substring_palindroma("reviver"), "reviver")

    def test_empate_retorna_o_primeiro(self):
        self.assertEqual(maior_substring_palindroma("abc"), "a")
        self.assertEqual(maior_substring_palindroma("abaxcdc"), "aba")

    def test_caracteres_repetidos(self):
        self.assertEqual(maior_substring_palindroma("a" * 1000), "a" * 1000)
        self.assertEqual(contar_substrings_palindromas("a" * 1000), 500500)

    def test_comparacao_exata(self):
        self.assertEqual(maior_substring_palindroma("Aba"), "A")
        self.assertEqual(maior_substring_palindroma("é|#|é"), "é|#|é")

    def test_igual_a_forca_bruta(self):
        for tamanho in range(1, 8):
            for letras in product("abc", repeat=tamanho):
                texto = "".join(letras)
                esperados = palindromos_por_forca_bruta(texto)
                with self.subTest(texto=texto):
                    self.assertEqual(
                        maior_substring_palindroma(texto), max(esperados, key=len)
                    )
                    self.assertEqual(
                        contar_substrings_palindromas(texto), len(esperados)
                    )


if __name__ == "__main__":
    unittest.main()
