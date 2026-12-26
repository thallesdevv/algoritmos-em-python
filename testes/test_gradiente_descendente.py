import math
import unittest

from algoritmos.gradiente_descendente import gradiente_numerico, minimizar


def gradiente_quadrado(ponto):
    """Gradiente de f(p) = soma(x²)."""
    return [2 * x for x in ponto]


def gradiente_vale(ponto):
    """Gradiente de f(x, y) = x² / 2 + 25y², um vale estreito."""
    return [ponto[0], 50 * ponto[1]]


class TestMinimizar(unittest.TestCase):
    def assert_pontos_proximos(self, obtido, esperado, casas=4):
        self.assertEqual(len(obtido), len(esperado))
        for a, b in zip(obtido, esperado):
            self.assertAlmostEqual(a, b, places=casas)

    def test_uma_variavel(self):
        resultado = minimizar(lambda p: [2 * (p[0] - 5)], [-10])
        self.assertTrue(resultado.convergiu)
        self.assert_pontos_proximos(resultado.ponto, [5])

    def test_varias_variaveis_com_negativos(self):
        alvo = [1.5, -2, 0, -7]
        resultado = minimizar(
            lambda p: [2 * (x - a) for x, a in zip(p, alvo)], [0, 0, 0, 0]
        )
        self.assertTrue(resultado.convergiu)
        self.assert_pontos_proximos(resultado.ponto, alvo)

    def test_inicio_no_minimo_nao_da_passos(self):
        resultado = minimizar(gradiente_quadrado, [0, 0])
        self.assertEqual(resultado.ponto, [0, 0])
        self.assertEqual(resultado.iteracoes, 0)
        self.assertTrue(resultado.convergiu)

    def test_minimo_local_depende_do_inicio(self):
        # f(x) = (x² - 1)² tem mínimos em -1 e 1.
        def gradiente(ponto):
            return [4 * ponto[0] * (ponto[0] ** 2 - 1)]

        self.assert_pontos_proximos(minimizar(gradiente, [0.5]).ponto, [1])
        self.assert_pontos_proximos(minimizar(gradiente, [-0.5]).ponto, [-1])

    def test_passos_com_momento(self):
        # 1 -> 1 - 0,2 = 0,8 -> 0,8 + (0,5 * -0,2 - 0,16) = 0,54
        resultado = minimizar(
            gradiente_quadrado, [1], taxa=0.1, momento=0.5, max_iteracoes=2
        )
        self.assert_pontos_proximos(resultado.ponto, [0.54], casas=12)

    def test_momento_acelera_em_vale_estreito(self):
        classico = minimizar(gradiente_vale, [10, 1], taxa=0.02)
        com_momento = minimizar(gradiente_vale, [10, 1], taxa=0.02, momento=0.8)
        self.assertTrue(classico.convergiu)
        self.assertTrue(com_momento.convergiu)
        self.assertLess(com_momento.iteracoes, classico.iteracoes)

    def test_limite_de_iteracoes(self):
        resultado = minimizar(gradiente_quadrado, [1], taxa=0.001, max_iteracoes=5)
        self.assertEqual(resultado.iteracoes, 5)
        self.assertFalse(resultado.convergiu)
        self.assertEqual(
            minimizar(gradiente_quadrado, [3], max_iteracoes=0).ponto, [3]
        )

    def test_taxa_grande_demais_diverge(self):
        with self.assertRaises(ValueError):
            minimizar(gradiente_quadrado, [1], taxa=1.1)

    def test_nao_altera_o_inicio(self):
        inicio = [4, -4]
        minimizar(gradiente_quadrado, inicio)
        self.assertEqual(inicio, [4, -4])

    def test_com_gradiente_numerico(self):
        def funcao(ponto):
            x, y = ponto
            return (x - 2) ** 2 + (x + y) ** 2

        resultado = minimizar(lambda p: gradiente_numerico(funcao, p), [0, 0])
        self.assertTrue(resultado.convergiu)
        self.assert_pontos_proximos(resultado.ponto, [2, -2])

    def test_entradas_invalidas(self):
        casos = [
            ([], {}),
            ([math.nan], {}),
            ([math.inf], {}),
            ([1], {"taxa": 0}),
            ([1], {"taxa": -0.1}),
            ([1], {"taxa": math.nan}),
            ([1], {"momento": -0.1}),
            ([1], {"momento": 1}),
            ([1], {"tolerancia": -1}),
            ([1], {"tolerancia": math.nan}),
            ([1], {"max_iteracoes": -1}),
        ]
        for inicio, opcoes in casos:
            with self.subTest(inicio=inicio, opcoes=opcoes):
                with self.assertRaises(ValueError):
                    minimizar(gradiente_quadrado, inicio, **opcoes)

    def test_gradiente_com_dimensao_errada(self):
        with self.assertRaises(ValueError):
            minimizar(lambda p: [1.0], [1, 2])


class TestGradienteNumerico(unittest.TestCase):
    def test_compara_com_derivada_exata(self):
        def funcao(ponto):
            return math.sin(ponto[0]) * math.exp(ponto[1])

        x, y = 0.7, -0.3
        obtido = gradiente_numerico(funcao, [x, y])
        self.assertAlmostEqual(obtido[0], math.cos(x) * math.exp(y), places=6)
        self.assertAlmostEqual(obtido[1], math.sin(x) * math.exp(y), places=6)

    def test_ponto_vazio(self):
        self.assertEqual(gradiente_numerico(lambda p: 1.0, []), [])

    def test_passo_invalido(self):
        for passo in (0, -1e-5, math.nan):
            with self.subTest(passo=passo):
                with self.assertRaises(ValueError):
                    gradiente_numerico(lambda p: p[0], [1], passo)


if __name__ == "__main__":
    unittest.main()
