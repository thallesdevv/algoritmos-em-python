import math
import unittest

from algoritmos.regra_de_simpson import regra_de_simpson


class TestRegraDeSimpson(unittest.TestCase):
    def test_exata_para_polinomio_cubico(self):
        # A integral de x³ - 2x + 1 entre -1 e 3 é 16.
        resultado = regra_de_simpson(lambda x: x**3 - 2 * x + 1, -1, 3, 2)
        self.assertAlmostEqual(resultado, 16)

    def test_funcoes_conhecidas(self):
        self.assertAlmostEqual(regra_de_simpson(math.sin, 0, math.pi), 2, places=6)
        self.assertAlmostEqual(regra_de_simpson(math.exp, 0, 1), math.e - 1, places=8)

    def test_funcao_constante(self):
        self.assertAlmostEqual(regra_de_simpson(lambda x: 5, 2, 6), 20)

    def test_area_abaixo_do_eixo_e_negativa(self):
        self.assertAlmostEqual(regra_de_simpson(lambda x: -x, 0, 2), -2)

    def test_intervalo_de_largura_zero(self):
        self.assertEqual(regra_de_simpson(math.cos, 1, 1), 0)

    def test_limites_invertidos_trocam_o_sinal(self):
        direta = regra_de_simpson(math.exp, 0, 1)
        self.assertAlmostEqual(regra_de_simpson(math.exp, 1, 0), -direta)

    def test_dobrar_as_partes_divide_o_erro_por_16(self):
        erro_10 = abs(regra_de_simpson(math.sin, 0, math.pi, 10) - 2)
        erro_20 = abs(regra_de_simpson(math.sin, 0, math.pi, 20) - 2)
        self.assertAlmostEqual(erro_10 / erro_20, 16, delta=0.5)

    def test_numero_de_partes_invalido(self):
        for partes in (-2, 0, 1, 7):
            with self.subTest(partes=partes), self.assertRaises(ValueError):
                regra_de_simpson(math.sin, 0, 1, partes)

    def test_limites_nao_finitos(self):
        for limite in (math.inf, -math.inf, math.nan):
            with self.subTest(limite=limite), self.assertRaises(ValueError):
                regra_de_simpson(math.sin, 0, limite)

    def test_funcao_sem_valor_finito(self):
        with self.assertRaises(ValueError):
            regra_de_simpson(lambda x: math.inf if x == 0 else 1 / x, 0, 1)


if __name__ == "__main__":
    unittest.main()
