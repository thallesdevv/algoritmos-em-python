import unittest

from algoritmos.palindromo import eh_frase_palindroma, eh_palindromo


class TestEhPalindromo(unittest.TestCase):
    def test_tamanho_impar(self):
        self.assertTrue(eh_palindromo("arara"))

    def test_tamanho_par(self):
        self.assertTrue(eh_palindromo("abba"))

    def test_nao_palindromo(self):
        self.assertFalse(eh_palindromo("banana"))
        self.assertFalse(eh_palindromo("ab"))

    def test_diferenca_apenas_no_centro(self):
        self.assertFalse(eh_palindromo("abcdba"))

    def test_texto_vazio(self):
        self.assertTrue(eh_palindromo(""))

    def test_um_caractere(self):
        self.assertTrue(eh_palindromo("x"))

    def test_caracteres_repetidos(self):
        self.assertTrue(eh_palindromo("aaaa"))

    def test_comparacao_exata(self):
        self.assertFalse(eh_palindromo("Arara"))
        self.assertFalse(eh_palindromo("arara "))


class TestEhFrasePalindroma(unittest.TestCase):
    def test_ignora_espacos_maiusculas_e_pontuacao(self):
        self.assertTrue(eh_frase_palindroma("A base do teto desaba."))
        self.assertTrue(eh_frase_palindroma("Anotaram a data da maratona"))

    def test_ignora_acentos(self):
        self.assertTrue(
            eh_frase_palindroma("Socorram-me, subi no ônibus em Marrocos!")
        )
        self.assertTrue(eh_frase_palindroma("áa"))

    def test_frase_nao_palindroma(self):
        self.assertFalse(eh_frase_palindroma("Algoritmos em Python"))

    def test_digitos_sao_considerados(self):
        self.assertTrue(eh_frase_palindroma("12/02/2021"))
        self.assertFalse(eh_frase_palindroma("12/02/2022"))

    def test_sem_letras_nem_digitos(self):
        for frase in ("", "   ", "?!..."):
            with self.subTest(frase=frase):
                with self.assertRaises(ValueError):
                    eh_frase_palindroma(frase)


if __name__ == "__main__":
    unittest.main()
