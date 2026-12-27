import math
import unittest

from algoritmos.interpolacao_de_lagrange import (
    coeficientes_de_lagrange,
    interpolacao_de_lagrange,
)


class TestInterpolacaoDeLagrange(unittest.TestCase):
    def test_reta_por_dois_pontos(self):
        self.assertAlmostEqual(
            interpolacao_de_lagrange([(1, 5), (3, 9)], 2), 7
        )

    def test_recupera_polinomio_cubico(self):
        def cubica(x):
            return 2 * x**3 - x**2 + 4 * x - 7

        pontos = [(x, cubica(x)) for x in (-2, 0, 1, 5)]
        for x in (-3, -0.5, 2, 4.25, 6):
            self.assertAlmostEqual(
                interpolacao_de_lagrange(pontos, x), cubica(x)
            )

    def test_passa_exatamente_pelos_pontos(self):
        pontos = [(-1.5, 2.3), (0.1, -4.7), (2.2, 0.0), (3.7, 8.9)]
        for x, y in pontos:
            self.assertEqual(interpolacao_de_lagrange(pontos, x), y)

    def test_um_ponto_gera_constante(self):
        self.assertEqual(interpolacao_de_lagrange([(2, 7)], 100), 7)

    def test_ordem_dos_pontos_nao_importa(self):
        pontos = [(0, 1), (1, 3), (2, 7), (4, -2)]
        self.assertAlmostEqual(
            interpolacao_de_lagrange(pontos, 2.5),
            interpolacao_de_lagrange(pontos[::-1], 2.5),
        )

    def test_aproxima_seno(self):
        pontos = [(k * math.pi / 8, math.sin(k * math.pi / 8)) for k in range(5)]
        self.assertAlmostEqual(
            interpolacao_de_lagrange(pontos, 1.0), math.sin(1.0), places=3
        )

    def test_x_nao_finito(self):
        for x in (math.nan, math.inf):
            with self.assertRaises(ValueError):
                interpolacao_de_lagrange([(0, 0), (1, 1)], x)


class TestCoeficientesDeLagrange(unittest.TestCase):
    def assert_coeficientes(self, pontos, esperados):
        obtidos = coeficientes_de_lagrange(pontos)
        self.assertEqual(len(obtidos), len(esperados))
        for obtido, esperado in zip(obtidos, esperados):
            self.assertAlmostEqual(obtido, esperado)

    def test_polinomio_cubico(self):
        # 2x³ - x² + 4x - 7
        self.assert_coeficientes(
            [(-2, -35), (0, -7), (1, -2), (2, 13)], [-7, 4, -1, 2]
        )

    def test_um_ponto(self):
        self.assert_coeficientes([(5, -3)], [-3])

    def test_pontos_colineares_zeram_grau_maior(self):
        self.assert_coeficientes([(0, 1), (1, 3), (2, 5)], [1, 2, 0])

    def test_concorda_com_a_avaliacao_direta(self):
        pontos = [(-1, 2), (0.5, -3), (2, 4), (3.5, 1)]
        coeficientes = coeficientes_de_lagrange(pontos)
        for x in (-2, 0, 1.25, 4):
            valor = sum(c * x**k for k, c in enumerate(coeficientes))
            self.assertAlmostEqual(valor, interpolacao_de_lagrange(pontos, x))


class TestPontosInvalidos(unittest.TestCase):
    def test_pontos_invalidos(self):
        casos = {
            "vazio": [],
            "abscissa repetida": [(1, 2), (1, 3)],
            "ponto duplicado": [(1, 2), (1.0, 2)],
            "nao finito": [(0, 0), (1, math.nan)],
            "ponto incompleto": [(0, 0), (1,)],
        }
        for nome, pontos in casos.items():
            with self.subTest(nome):
                with self.assertRaises(ValueError):
                    interpolacao_de_lagrange(pontos, 0)
                with self.assertRaises(ValueError):
                    coeficientes_de_lagrange(pontos)


if __name__ == "__main__":
    unittest.main()
