import math
import unittest

from algoritmos.coeficiente_binomial import coeficiente_binomial, linha_de_pascal


class TestCoeficienteBinomial(unittest.TestCase):
    def test_valores_conhecidos(self):
        self.assertEqual(coeficiente_binomial(5, 2), 10)
        self.assertEqual(coeficiente_binomial(10, 3), 120)
        self.assertEqual(coeficiente_binomial(60, 6), 50063860)

    def test_extremos(self):
        self.assertEqual(coeficiente_binomial(0, 0), 1)
        self.assertEqual(coeficiente_binomial(7, 0), 1)
        self.assertEqual(coeficiente_binomial(7, 7), 1)
        self.assertEqual(coeficiente_binomial(7, 1), 7)

    def test_k_maior_que_n(self):
        self.assertEqual(coeficiente_binomial(3, 5), 0)
        self.assertEqual(coeficiente_binomial(0, 1), 0)

    def test_simetria(self):
        for k in range(21):
            self.assertEqual(
                coeficiente_binomial(20, k), coeficiente_binomial(20, 20 - k)
            )

    def test_compara_com_math_comb(self):
        for n in range(30):
            for k in range(n + 3):
                with self.subTest(n=n, k=k):
                    self.assertEqual(coeficiente_binomial(n, k), math.comb(n, k))

    def test_numeros_grandes(self):
        self.assertEqual(coeficiente_binomial(1000, 500), math.comb(1000, 500))

    def test_negativos(self):
        for n, k in [(-1, 0), (5, -1), (-2, -3)]:
            with self.subTest(n=n, k=k):
                with self.assertRaises(ValueError):
                    coeficiente_binomial(n, k)


class TestLinhaDePascal(unittest.TestCase):
    def test_primeiras_linhas(self):
        self.assertEqual(linha_de_pascal(0), [1])
        self.assertEqual(linha_de_pascal(1), [1, 1])
        self.assertEqual(linha_de_pascal(2), [1, 2, 1])
        self.assertEqual(linha_de_pascal(5), [1, 5, 10, 10, 5, 1])

    def test_concorda_com_coeficiente_binomial(self):
        esperado = [coeficiente_binomial(25, k) for k in range(26)]
        self.assertEqual(linha_de_pascal(25), esperado)

    def test_soma_e_potencia_de_dois(self):
        for n in range(15):
            self.assertEqual(sum(linha_de_pascal(n)), 2**n)

    def test_negativo(self):
        with self.assertRaises(ValueError):
            linha_de_pascal(-1)


if __name__ == "__main__":
    unittest.main()
