import math
import unittest

from algoritmos.raiz_quadrada_newton import raiz_quadrada, raiz_quadrada_inteira


class TestRaizQuadrada(unittest.TestCase):
    def test_quadrados_perfeitos(self):
        for raiz in range(1, 200):
            self.assertAlmostEqual(raiz_quadrada(raiz * raiz), raiz)

    def test_raizes_irracionais(self):
        for numero in (2, 3, 10, 12.5, 999):
            self.assertAlmostEqual(raiz_quadrada(numero), math.sqrt(numero))

    def test_zero_e_um(self):
        self.assertEqual(raiz_quadrada(0), 0.0)
        self.assertEqual(raiz_quadrada(1), 1.0)

    def test_entre_zero_e_um(self):
        self.assertAlmostEqual(raiz_quadrada(0.01), 0.1)

    def test_valores_extremos(self):
        for numero in (1e-300, 1e-20, 1e20, 1.7e308):
            self.assertTrue(
                math.isclose(raiz_quadrada(numero), math.sqrt(numero), rel_tol=1e-12)
            )

    def test_negativo(self):
        with self.assertRaises(ValueError):
            raiz_quadrada(-4)

    def test_infinito_e_nan(self):
        for numero in (math.inf, -math.inf, math.nan):
            with self.assertRaises(ValueError):
                raiz_quadrada(numero)


class TestRaizQuadradaInteira(unittest.TestCase):
    def test_compara_com_math_isqrt(self):
        for numero in range(2000):
            self.assertEqual(raiz_quadrada_inteira(numero), math.isqrt(numero))

    def test_numeros_enormes(self):
        raiz = 10**60 + 7
        self.assertEqual(raiz_quadrada_inteira(raiz * raiz), raiz)
        self.assertEqual(raiz_quadrada_inteira(raiz * raiz - 1), raiz - 1)

    def test_negativo(self):
        with self.assertRaises(ValueError):
            raiz_quadrada_inteira(-1)


if __name__ == "__main__":
    unittest.main()
