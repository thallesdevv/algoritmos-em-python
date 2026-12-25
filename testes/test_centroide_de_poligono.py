import unittest

from algoritmos.centroide_de_poligono import centroide_de_poligono


class TestCentroideDePoligono(unittest.TestCase):
    def assertPontoQuaseIgual(self, obtido, esperado):
        self.assertAlmostEqual(obtido[0], esperado[0])
        self.assertAlmostEqual(obtido[1], esperado[1])

    def test_retangulo(self):
        self.assertPontoQuaseIgual(
            centroide_de_poligono([(0, 0), (4, 0), (4, 2), (0, 2)]), (2, 1)
        )

    def test_triangulo_e_a_media_dos_vertices(self):
        self.assertPontoQuaseIgual(
            centroide_de_poligono([(1, 1), (4, 2), (1, 6)]), (2, 3)
        )

    def test_nao_convexo_em_l(self):
        # Retângulo 2x1 com centro (1, 0.5) e quadrado 1x1 com centro (0.5, 1.5).
        vertices = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
        self.assertPontoQuaseIgual(centroide_de_poligono(vertices), (5 / 6, 5 / 6))

    def test_centroide_fora_do_poligono(self):
        # Um U: 3x3 menos o vão de 1x2.8 no alto, com centro (1.5, 1.6).
        vertices = [
            (0, 0), (3, 0), (3, 3), (2, 3), (2, 0.2), (1, 0.2), (1, 3), (0, 3),
        ]
        x, y = centroide_de_poligono(vertices)
        self.assertPontoQuaseIgual((x, y), (1.5, (9 * 1.5 - 2.8 * 1.6) / 6.2))
        self.assertTrue(1 < x < 2 and y > 0.2)

    def test_sentido_e_vertice_inicial_nao_importam(self):
        vertices = [(0, 0), (2, 0), (2, 1), (1, 1), (1, 2), (0, 2)]
        for i in range(len(vertices)):
            girado = vertices[i:] + vertices[:i]
            self.assertPontoQuaseIgual(centroide_de_poligono(girado), (5 / 6, 5 / 6))
            self.assertPontoQuaseIgual(
                centroide_de_poligono(girado[::-1]), (5 / 6, 5 / 6)
            )

    def test_vertice_no_meio_do_lado_nao_altera(self):
        vertices = [(0, 0), (1, 0), (3, 0), (4, 0), (4, 2), (0, 2)]
        self.assertPontoQuaseIgual(centroide_de_poligono(vertices), (2, 1))

    def test_vertice_duplicado_nao_altera(self):
        vertices = [(0, 0), (0, 0), (4, 0), (4, 2), (4, 2), (0, 2)]
        self.assertPontoQuaseIgual(centroide_de_poligono(vertices), (2, 1))

    def test_coordenadas_negativas(self):
        self.assertPontoQuaseIgual(
            centroide_de_poligono([(-5, -3), (-1, -3), (-1, -1), (-5, -1)]), (-3, -2)
        )

    def test_longe_da_origem(self):
        d = 1e9
        vertices = [(d, d), (d + 1, d), (d + 1, d + 1), (d, d + 1)]
        self.assertEqual(centroide_de_poligono(vertices), (d + 0.5, d + 0.5))

    def test_menos_de_tres_vertices(self):
        for vertices in ([], [(0, 0)], [(0, 0), (1, 1)]):
            with self.subTest(vertices=vertices), self.assertRaises(ValueError):
                centroide_de_poligono(vertices)

    def test_area_nula(self):
        for vertices in (
            [(1, 1), (1, 1), (1, 1)],
            [(0, 0), (1, 1), (2, 2)],
            [(0.1, 0.3), (0.2, 0.6), (0.7, 2.1)],
        ):
            with self.subTest(vertices=vertices), self.assertRaises(ValueError):
                centroide_de_poligono(vertices)

    def test_coordenadas_nao_finitas(self):
        for valor in (float("inf"), float("nan")):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                centroide_de_poligono([(0, 0), (1, 0), (0, valor)])


if __name__ == "__main__":
    unittest.main()
