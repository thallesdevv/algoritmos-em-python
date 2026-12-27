import unittest

from algoritmos.jaro_winkler import similaridade_jaro, similaridade_jaro_winkler


class TestJaroWinkler(unittest.TestCase):
    def test_valores_conhecidos_de_jaro(self):
        self.assertAlmostEqual(similaridade_jaro("MARTHA", "MARHTA"), 17 / 18)
        self.assertAlmostEqual(similaridade_jaro("DIXON", "DICKSONX"), 23 / 30)
        self.assertAlmostEqual(similaridade_jaro("DWAYNE", "DUANE"), 37 / 45)

    def test_valores_conhecidos_de_jaro_winkler(self):
        self.assertAlmostEqual(
            similaridade_jaro_winkler("MARTHA", "MARHTA"), 0.9611, places=4
        )
        self.assertAlmostEqual(
            similaridade_jaro_winkler("DWAYNE", "DUANE"), 0.84, places=4
        )

    def test_textos_iguais(self):
        self.assertEqual(similaridade_jaro_winkler("joão", "joão"), 1.0)
        self.assertEqual(similaridade_jaro_winkler("a", "a"), 1.0)

    def test_textos_vazios(self):
        self.assertEqual(similaridade_jaro_winkler("", ""), 1.0)
        self.assertEqual(similaridade_jaro_winkler("", "abc"), 0.0)
        self.assertEqual(similaridade_jaro_winkler("abc", ""), 0.0)

    def test_nada_em_comum(self):
        self.assertEqual(similaridade_jaro_winkler("abc", "xyz"), 0.0)
        self.assertEqual(similaridade_jaro_winkler("a", "b"), 0.0)

    def test_caracteres_iguais_fora_da_janela(self):
        self.assertEqual(similaridade_jaro("ab", "ba"), 0.0)

    def test_caracteres_repetidos_contam_uma_vez(self):
        self.assertAlmostEqual(similaridade_jaro("aaaa", "a"), 0.75)

    def test_simetria(self):
        for a, b in [("DIXON", "DICKSONX"), ("maria", "mariana"), ("aab", "aba")]:
            self.assertAlmostEqual(
                similaridade_jaro_winkler(a, b), similaridade_jaro_winkler(b, a)
            )

    def test_prefixo_limitado_a_quatro_caracteres(self):
        jaro = similaridade_jaro("abcdefgh", "abcdefxy")
        self.assertAlmostEqual(
            similaridade_jaro_winkler("abcdefgh", "abcdefxy"),
            jaro + 4 * 0.1 * (1 - jaro),
        )

    def test_peso_zero_equivale_a_jaro(self):
        self.assertEqual(
            similaridade_jaro_winkler("MARTHA", "MARHTA", 0),
            similaridade_jaro("MARTHA", "MARHTA"),
        )

    def test_peso_invalido(self):
        for peso in (-0.1, 0.3):
            with self.assertRaises(ValueError):
                similaridade_jaro_winkler("abc", "abd", peso)


if __name__ == "__main__":
    unittest.main()
