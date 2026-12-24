import math
import unittest

from algoritmos.area_de_poligono import area_com_sinal, area_de_poligono


class TestAreaDePoligono(unittest.TestCase):
    def test_triangulo(self):
        self.assertEqual(area_de_poligono([(0, 0), (4, 0), (0, 3)]), 6)

    def test_retangulo(self):
        self.assertEqual(area_de_poligono([(1, 1), (6, 1), (6, 3), (1, 3)]), 10)

    def test_poligono_concavo(self):
        # Quadrado 4x4 com um entalhe triangular de área 4 no lado de cima.
        vertices = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]
        self.assertEqual(area_de_poligono(vertices), 12)

    def test_concavo_a_partir_de_qualquer_vertice(self):
        vertices = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]
        for i in range(len(vertices)):
            with self.subTest(inicio=i):
                self.assertEqual(area_com_sinal(vertices[i:] + vertices[:i]), 12)

    def test_sinal_indica_o_sentido(self):
        anti_horario = [(0, 0), (2, 0), (2, 2), (0, 2)]
        horario = anti_horario[::-1]
        self.assertEqual(area_com_sinal(anti_horario), 4)
        self.assertEqual(area_com_sinal(horario), -4)
        self.assertEqual(area_de_poligono(horario), 4)

    def test_coordenadas_negativas(self):
        vertices = [(-3, -2), (-1, -2), (-1, 2), (-3, 2)]
        self.assertEqual(area_de_poligono(vertices), 8)

    def test_pontos_colineares_tem_area_zero(self):
        self.assertEqual(area_de_poligono([(0, 0), (1, 1), (2, 2)]), 0)

    def test_vertices_duplicados_nao_mudam_a_area(self):
        vertices = [(0, 0), (2, 0), (2, 0), (2, 2), (0, 2), (0, 0)]
        self.assertEqual(area_de_poligono(vertices), 4)

    def test_hexagono_regular(self):
        vertices = [
            (math.cos(math.pi * i / 3), math.sin(math.pi * i / 3))
            for i in range(6)
        ]
        self.assertAlmostEqual(area_de_poligono(vertices), 3 * math.sqrt(3) / 2)

    def test_longe_da_origem_mantem_a_precisao(self):
        d = 1e9
        vertices = [(d, d), (d + 1, d), (d + 1, d + 1), (d, d + 1)]
        self.assertEqual(area_de_poligono(vertices), 1)

    def test_menos_de_tres_vertices(self):
        for vertices in ([], [(0, 0)], [(0, 0), (1, 1)]):
            with self.subTest(vertices=vertices):
                with self.assertRaises(ValueError):
                    area_de_poligono(vertices)
                with self.assertRaises(ValueError):
                    area_com_sinal(vertices)


if __name__ == "__main__":
    unittest.main()
