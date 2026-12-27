import math
import unittest

from algoritmos.bissecao import bissecao


class TestBissecao(unittest.TestCase):
    def test_raiz_de_dois(self):
        self.assertAlmostEqual(bissecao(lambda x: x * x - 2, 0, 2), math.sqrt(2), places=9)

    def test_funcao_decrescente(self):
        self.assertAlmostEqual(bissecao(math.cos, 0, 3), math.pi / 2, places=9)

    def test_raiz_negativa(self):
        self.assertAlmostEqual(bissecao(lambda x: x**3 + 27, -10, 0), -3, places=9)

    def test_raiz_nos_extremos(self):
        self.assertEqual(bissecao(lambda x: x - 1, 1, 5), 1)
        self.assertEqual(bissecao(lambda x: x - 5, 1, 5), 5)

    def test_intervalo_de_um_ponto(self):
        self.assertEqual(bissecao(lambda x: x - 4, 4, 4), 4)
        with self.assertRaises(ValueError):
            bissecao(lambda x: x, 4, 4)

    def test_respeita_a_tolerancia(self):
        for tolerancia in (0.5, 1e-2, 1e-6):
            raiz = bissecao(lambda x: x - math.e, 0, 10, tolerancia)
            self.assertLessEqual(abs(raiz - math.e), tolerancia)

    def test_tolerancia_menor_que_a_precisao_termina(self):
        raiz = bissecao(lambda x: x * x - 2, 0, 2, 1e-300)
        self.assertAlmostEqual(raiz, math.sqrt(2), places=14)

    def test_valores_muito_pequenos(self):
        raiz = bissecao(lambda x: (x - 1) * 1e-200, 0, 5)
        self.assertAlmostEqual(raiz, 1, places=9)

    def test_intervalo_enorme(self):
        raiz = bissecao(lambda x: x - 7, -1.7e308, 1.7e308)
        self.assertAlmostEqual(raiz, 7, places=9)

    def test_sinais_iguais(self):
        with self.assertRaises(ValueError):
            bissecao(lambda x: x * x + 1, -1, 1)

    def test_intervalo_invalido(self):
        for a, b in ((2, 0), (0, math.inf), (math.nan, 1)):
            with self.assertRaises(ValueError):
                bissecao(lambda x: x - 1, a, b)

    def test_tolerancia_invalida(self):
        for tolerancia in (0, -1e-3, math.nan):
            with self.assertRaises(ValueError):
                bissecao(lambda x: x - 1, 0, 3, tolerancia)

    def test_funcao_indefinida(self):
        with self.assertRaises(ValueError):
            bissecao(lambda x: math.nan, 0, 1)


if __name__ == "__main__":
    unittest.main()
