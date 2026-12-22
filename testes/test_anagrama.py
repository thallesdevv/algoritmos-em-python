import unittest

from algoritmos.anagrama import sao_anagramas, sao_frases_anagramas


class TestSaoAnagramas(unittest.TestCase):
    def test_anagramas(self):
        self.assertTrue(sao_anagramas("amor", "roma"))
        self.assertTrue(sao_anagramas("roma", "amor"))

    def test_nao_anagramas(self):
        self.assertFalse(sao_anagramas("casa", "saco"))

    def test_tamanhos_diferentes(self):
        self.assertFalse(sao_anagramas("amor", "amora"))
        self.assertFalse(sao_anagramas("amora", "amor"))

    def test_mesmas_letras_em_quantidades_diferentes(self):
        self.assertFalse(sao_anagramas("aab", "abb"))

    def test_caracteres_repetidos(self):
        self.assertTrue(sao_anagramas("aabb", "baba"))

    def test_textos_vazios(self):
        self.assertTrue(sao_anagramas("", ""))
        self.assertFalse(sao_anagramas("", "a"))

    def test_um_caractere(self):
        self.assertTrue(sao_anagramas("x", "x"))
        self.assertFalse(sao_anagramas("x", "y"))

    def test_comparacao_exata(self):
        self.assertFalse(sao_anagramas("Amor", "roma"))
        self.assertFalse(sao_anagramas("amor ", "roma"))


class TestSaoFrasesAnagramas(unittest.TestCase):
    def test_ignora_maiusculas_e_acentos(self):
        self.assertTrue(sao_frases_anagramas("América", "Iracema"))

    def test_ignora_espacos_e_pontuacao(self):
        self.assertTrue(sao_frases_anagramas("O amor!", "Roma, o"))

    def test_frases_nao_anagramas(self):
        self.assertFalse(sao_frases_anagramas("Algoritmos", "Python"))

    def test_digitos_sao_considerados(self):
        self.assertTrue(sao_frases_anagramas("sala 12", "alas 21"))
        self.assertFalse(sao_frases_anagramas("sala 12", "alas 22"))

    def test_sem_letras_nem_digitos(self):
        for primeira, segunda in (("", "amor"), ("amor", "?!"), (" ", " ")):
            with self.subTest(primeira=primeira, segunda=segunda):
                with self.assertRaises(ValueError):
                    sao_frases_anagramas(primeira, segunda)


if __name__ == "__main__":
    unittest.main()
