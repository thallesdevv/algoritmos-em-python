import random
import unittest

from algoritmos.regressao_linear import (
    coeficiente_de_determinacao,
    prever,
    regressao_linear,
)


class TestRegressaoLinear(unittest.TestCase):
    def assert_reta(self, x, y, inclinacao, intercepto):
        a, b = regressao_linear(x, y)
        self.assertAlmostEqual(a, inclinacao)
        self.assertAlmostEqual(b, intercepto)

    def test_pontos_alinhados(self):
        self.assert_reta([1, 2, 3, 4], [3, 5, 7, 9], 2, 1)

    def test_pontos_com_ruido(self):
        self.assert_reta([1, 2, 3, 4, 5], [2, 4, 5, 4, 5], 0.6, 2.2)

    def test_dois_pontos(self):
        self.assert_reta([0, 4], [1, 3], 0.5, 1)

    def test_valores_negativos_e_fora_de_ordem(self):
        self.assert_reta([2, -3, 0], [-2, 13, 4], -3, 4)

    def test_x_duplicado(self):
        self.assert_reta([0, 0, 2, 2], [0, 2, 4, 6], 2, 1)

    def test_y_constante(self):
        self.assert_reta([1, 2, 3], [7, 7, 7], 0, 7)

    def test_reta_minimiza_o_erro_quadratico(self):
        gerador = random.Random(42)
        x = [gerador.uniform(-10, 10) for _ in range(50)]
        y = [3 * xi - 2 + gerador.gauss(0, 1) for xi in x]
        a, b = regressao_linear(x, y)

        def erro(inclinacao, intercepto):
            return sum(
                (yi - prever(xi, inclinacao, intercepto)) ** 2 for xi, yi in zip(x, y)
            )

        for delta_a, delta_b in [(0.01, 0), (-0.01, 0), (0, 0.01), (0, -0.01)]:
            self.assertLess(erro(a, b), erro(a + delta_a, b + delta_b))

    def test_entradas_invalidas(self):
        casos = [
            ([], []),
            ([1], [2]),
            ([1, 2], [1]),
            ([0.1, 0.1, 0.1], [1, 2, 3]),
            ([1, float("nan")], [1, 2]),
            ([1, 2], [1, float("inf")]),
        ]
        for x, y in casos:
            with self.subTest(x=x, y=y), self.assertRaises(ValueError):
                regressao_linear(x, y)


class TestPrever(unittest.TestCase):
    def test_valor_na_reta(self):
        self.assertEqual(prever(-2, 3, 1), -5)


class TestCoeficienteDeDeterminacao(unittest.TestCase):
    def test_ajuste_perfeito(self):
        self.assertAlmostEqual(coeficiente_de_determinacao([0, 1], [1, 3], 2, 1), 1)

    def test_ajuste_com_ruido(self):
        x, y = [1, 2, 3, 4, 5], [2, 4, 5, 4, 5]
        r2 = coeficiente_de_determinacao(x, y, *regressao_linear(x, y))
        self.assertAlmostEqual(r2, 0.6)

    def test_reta_pior_que_a_media(self):
        self.assertLess(coeficiente_de_determinacao([1, 2, 3], [1, 2, 3], -1, 0), 0)

    def test_entradas_invalidas(self):
        for x, y in [([], []), ([1, 2], [1]), ([1, 2], [3, 3])]:
            with self.subTest(x=x, y=y), self.assertRaises(ValueError):
                coeficiente_de_determinacao(x, y, 1, 0)


if __name__ == "__main__":
    unittest.main()
