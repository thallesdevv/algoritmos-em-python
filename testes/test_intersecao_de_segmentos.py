import unittest
from itertools import product

from algoritmos.intersecao_de_segmentos import ponto_de_intersecao, segmentos_se_cruzam


class TestIntersecaoDeSegmentos(unittest.TestCase):
    def test_cruzamento_no_interior(self):
        primeiro, segundo = ((0, 0), (4, 4)), ((0, 4), (4, 0))
        self.assertTrue(segmentos_se_cruzam(primeiro, segundo))
        self.assertEqual(ponto_de_intersecao(primeiro, segundo), (2.0, 2.0))

    def test_coordenadas_negativas_e_fracionarias(self):
        x, y = ponto_de_intersecao(((-3, -1), (0, 0)), ((-2, 0), (-1, -1)))
        self.assertAlmostEqual(x, -1.5)
        self.assertAlmostEqual(y, -0.5)

    def test_retas_se_cruzam_mas_segmentos_nao(self):
        primeiro, segundo = ((0, 0), (1, 1)), ((0, 4), (4, 0))
        self.assertFalse(segmentos_se_cruzam(primeiro, segundo))
        self.assertIsNone(ponto_de_intersecao(primeiro, segundo))

    def test_paralelos(self):
        primeiro, segundo = ((0, 0), (4, 0)), ((0, 1), (4, 1))
        self.assertFalse(segmentos_se_cruzam(primeiro, segundo))
        self.assertIsNone(ponto_de_intersecao(primeiro, segundo))

    def test_ponta_em_comum(self):
        self.assertEqual(ponto_de_intersecao(((0, 0), (2, 0)), ((2, 0), (2, 3))), (2.0, 0.0))

    def test_ponta_no_meio_do_outro(self):
        self.assertEqual(ponto_de_intersecao(((0, 0), (4, 0)), ((1, 0), (1, 3))), (1.0, 0.0))

    def test_colineares_separados(self):
        primeiro, segundo = ((0, 0), (1, 1)), ((2, 2), (3, 3))
        self.assertFalse(segmentos_se_cruzam(primeiro, segundo))
        self.assertIsNone(ponto_de_intersecao(primeiro, segundo))

    def test_colineares_que_se_tocam_em_um_ponto(self):
        self.assertEqual(ponto_de_intersecao(((0, 0), (1, 1)), ((1, 1), (3, 3))), (1.0, 1.0))

    def test_sobreposicao_nao_tem_ponto_unico(self):
        primeiro = ((0, 0), (3, 0))
        for segundo in [((1, 0), (5, 0)), ((1, 0), (2, 0)), primeiro]:
            with self.subTest(segundo=segundo):
                self.assertTrue(segmentos_se_cruzam(primeiro, segundo))
                self.assertIsNone(ponto_de_intersecao(primeiro, segundo))

    def test_segmento_reduzido_a_um_ponto(self):
        segmento = ((0, 0), (2, 2))
        self.assertEqual(ponto_de_intersecao(((1, 1), (1, 1)), segmento), (1.0, 1.0))
        self.assertFalse(segmentos_se_cruzam(((3, 3), (3, 3)), segmento))
        self.assertTrue(segmentos_se_cruzam(((1, 1), (1, 1)), ((1, 1), (1, 1))))
        self.assertFalse(segmentos_se_cruzam(((1, 1), (1, 1)), ((2, 1), (2, 1))))

    def test_ordem_nao_muda_o_resultado(self):
        pontos = list(product(range(3), repeat=2))
        for a, b, c, d in product(pontos, repeat=4):
            esperado = segmentos_se_cruzam((a, b), (c, d))
            self.assertEqual(segmentos_se_cruzam((c, d), (a, b)), esperado)
            self.assertEqual(segmentos_se_cruzam((b, a), (c, d)), esperado)

    def test_coordenadas_invalidas(self):
        for invalida in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(invalida=invalida):
                with self.assertRaises(ValueError):
                    segmentos_se_cruzam(((0, 0), (invalida, 1)), ((0, 1), (1, 0)))
                with self.assertRaises(ValueError):
                    ponto_de_intersecao(((0, 0), (1, 1)), ((0, invalida), (1, 0)))


if __name__ == "__main__":
    unittest.main()
