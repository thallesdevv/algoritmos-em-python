import math
import unittest

from algoritmos.metodo_da_secante import metodo_da_secante


class TestMetodoDaSecante(unittest.TestCase):
    def test_raiz_de_dois(self):
        raiz = metodo_da_secante(lambda x: x * x - 2, 1, 2)
        self.assertAlmostEqual(raiz, math.sqrt(2), places=9)

    def test_funcao_transcendental(self):
        raiz = metodo_da_secante(lambda x: math.cos(x) - x, 0, 1)
        self.assertAlmostEqual(math.cos(raiz), raiz, places=9)

    def test_raiz_negativa(self):
        raiz = metodo_da_secante(lambda x: x**3 + 27, -5, -4)
        self.assertAlmostEqual(raiz, -3, places=9)

    def test_raiz_fora_do_intervalo_inicial(self):
        raiz = metodo_da_secante(lambda x: x * x - 100, 1, 2)
        self.assertAlmostEqual(raiz, 10, places=9)

    def test_raiz_dupla_sem_troca_de_sinal(self):
        raiz = metodo_da_secante(lambda x: (x - 1) ** 2, 2, 3)
        self.assertAlmostEqual(raiz, 1, places=8)

    def test_funcao_linear_converge_em_uma_iteracao(self):
        raiz = metodo_da_secante(lambda x: 2 * x - 6, 0, 1, max_iteracoes=1)
        self.assertEqual(raiz, 3)

    def test_aproximacao_inicial_ja_e_raiz(self):
        self.assertEqual(metodo_da_secante(lambda x: x - 1, 1, 5), 1)
        self.assertEqual(metodo_da_secante(lambda x: x - 5, 1, 5), 5)

    def test_ordem_das_aproximacoes(self):
        raiz = metodo_da_secante(lambda x: x * x - 2, 2, 1)
        self.assertAlmostEqual(raiz, math.sqrt(2), places=9)

    def test_tolerancia_menor_que_a_precisao_termina(self):
        for n in (2, 3, 5, 7, 1e10):
            raiz = metodo_da_secante(lambda x: x * x - n, n, n / 2, 1e-300)
            self.assertTrue(math.isclose(raiz, math.sqrt(n), rel_tol=1e-14))

    def test_valores_muito_pequenos_e_muito_grandes(self):
        for escala in (1e-200, 1e307):
            raiz = metodo_da_secante(lambda x: (x - 1) * escala, -8, 9)
            self.assertAlmostEqual(raiz, 1, places=9)

    def test_secante_horizontal(self):
        for funcao in (lambda x: x * x + 1, lambda x: 4):
            with self.assertRaisesRegex(ValueError, "horizontal"):
                metodo_da_secante(funcao, -1, 1)

    def test_nao_converge(self):
        with self.assertRaisesRegex(ValueError, "não convergiu"):
            metodo_da_secante(lambda x: x * x - 2, 1, 2, max_iteracoes=2)

    def test_aproximacoes_invalidas(self):
        for x0, x1 in ((2, 2), (0, math.inf), (math.nan, 1)):
            with self.assertRaises(ValueError):
                metodo_da_secante(lambda x: x - 1, x0, x1)

    def test_parametros_invalidos(self):
        for tolerancia in (0, -1e-3, math.nan):
            with self.assertRaises(ValueError):
                metodo_da_secante(lambda x: x - 1, 0, 3, tolerancia)
        with self.assertRaises(ValueError):
            metodo_da_secante(lambda x: x - 1, 0, 3, max_iteracoes=0)

    def test_funcao_indefinida(self):
        for valor in (math.nan, math.inf):
            with self.assertRaises(ValueError):
                metodo_da_secante(lambda x: valor, 0, 1)


if __name__ == "__main__":
    unittest.main()
