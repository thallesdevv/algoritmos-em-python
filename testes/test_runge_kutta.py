import math
import unittest

from algoritmos.runge_kutta import runge_kutta, runge_kutta_sistema


class TestRungeKutta(unittest.TestCase):
    def test_crescimento_exponencial(self):
        for x, y in runge_kutta(lambda x, y: y, 0, 1, 2):
            self.assertAlmostEqual(y, math.exp(x), places=6)

    def test_equacao_que_depende_de_x_e_y(self):
        # y' = x + y com y(0) = 1 tem solucao y = 2e^x - x - 1.
        _, y = runge_kutta(lambda x, y: x + y, 0, 1, 1)[-1]
        self.assertAlmostEqual(y, 2 * math.e - 2, places=7)

    def test_exato_para_solucao_cubica(self):
        _, y = runge_kutta(lambda x, y: 3 * x**2, -1, -1, 2, passos=1)[-1]
        self.assertAlmostEqual(y, 8)

    def test_erro_de_quarta_ordem(self):
        def erro(passos):
            _, y = runge_kutta(lambda x, y: y, 0, 1, 1, passos)[-1]
            return abs(y - math.e)

        self.assertAlmostEqual(erro(20) / erro(40), 16, delta=1)

    def test_quantidade_de_pontos_e_extremos(self):
        pontos = runge_kutta(lambda x, y: -y, 0, 5, 0.7, passos=7)
        self.assertEqual(len(pontos), 8)
        self.assertEqual(pontos[0], (0, 5))
        self.assertEqual(pontos[-1][0], 0.7)

    def test_integracao_para_tras(self):
        x, y = runge_kutta(lambda x, y: y, 1, math.e, 0)[-1]
        self.assertEqual(x, 0)
        self.assertAlmostEqual(y, 1, places=7)

    def test_intervalo_nulo_mantem_o_valor(self):
        self.assertEqual(runge_kutta(lambda x, y: y, 2, 3, 2, 1), [(2, 3), (2, 3)])

    def test_passos_invalidos(self):
        for passos in (0, -1, 1.5, True):
            with self.subTest(passos=passos), self.assertRaises(ValueError):
                runge_kutta(lambda x, y: y, 0, 1, 1, passos)

    def test_valores_nao_finitos(self):
        for x0, y0, x1 in ((math.nan, 1, 1), (0, math.inf, 1), (0, 1, math.inf)):
            with self.subTest(x0=x0, y0=y0, x1=x1), self.assertRaises(ValueError):
                runge_kutta(lambda x, y: y, x0, y0, x1)


class TestRungeKuttaSistema(unittest.TestCase):
    def test_oscilador_harmonico(self):
        for x, (posicao, velocidade) in runge_kutta_sistema(
            lambda x, e: [e[1], -e[0]], 0, [1, 0], 2 * math.pi, 200
        ):
            self.assertAlmostEqual(posicao, math.cos(x), places=6)
            self.assertAlmostEqual(velocidade, -math.sin(x), places=6)

    def test_nao_altera_o_estado_inicial(self):
        estado = [1, 2]
        runge_kutta_sistema(lambda x, e: e, 0, estado, 1)
        self.assertEqual(estado, [1, 2])

    def test_estado_vazio(self):
        with self.assertRaises(ValueError):
            runge_kutta_sistema(lambda x, e: [], 0, [], 1)

    def test_derivada_com_tamanho_errado(self):
        with self.assertRaises(ValueError):
            runge_kutta_sistema(lambda x, e: [1.0], 0, [1, 2], 1)


if __name__ == "__main__":
    unittest.main()
