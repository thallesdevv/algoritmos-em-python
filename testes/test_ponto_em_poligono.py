import unittest

from algoritmos.ponto_em_poligono import ponto_em_poligono, ponto_no_contorno

QUADRADO = [(0, 0), (4, 0), (4, 4), (0, 4)]
# Quadrado 4x4 com um entalhe triangular no lado de cima.
CONCAVO = [(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]
LOSANGO = [(0, -2), (2, 0), (0, 2), (-2, 0)]


class TestPontoEmPoligono(unittest.TestCase):
    def test_dentro_do_quadrado(self):
        self.assertTrue(ponto_em_poligono((1, 3), QUADRADO))

    def test_fora_em_todas_as_direcoes(self):
        for ponto in [(-1, 2), (5, 2), (2, -1), (2, 5), (-1, -1), (5, 5)]:
            with self.subTest(ponto=ponto):
                self.assertFalse(ponto_em_poligono(ponto, QUADRADO))

    def test_poligono_concavo(self):
        self.assertFalse(ponto_em_poligono((2, 3), CONCAVO))
        self.assertTrue(ponto_em_poligono((2, 1), CONCAVO))
        self.assertTrue(ponto_em_poligono((0.5, 3), CONCAVO))
        self.assertTrue(ponto_em_poligono((3.5, 3), CONCAVO))

    def test_raio_passa_por_vertice(self):
        self.assertTrue(ponto_em_poligono((0, 0), LOSANGO))
        self.assertFalse(ponto_em_poligono((-3, 0), LOSANGO))
        self.assertFalse(ponto_em_poligono((-1, 2), LOSANGO))
        self.assertFalse(ponto_em_poligono((-1, -2), LOSANGO))
        self.assertTrue(ponto_em_poligono((1, 2), CONCAVO))

    def test_raio_passa_por_lado_horizontal(self):
        self.assertFalse(ponto_em_poligono((-1, 0), QUADRADO))
        self.assertFalse(ponto_em_poligono((-1, 4), QUADRADO))
        # O raio que sai de (1, 2) percorre o degrau entre (2, 2) e (4, 2).
        degrau = [(0, 0), (4, 0), (4, 2), (2, 2), (2, 4), (0, 4)]
        self.assertTrue(ponto_em_poligono((1, 2), degrau))
        self.assertFalse(ponto_em_poligono((-1, 2), degrau))

    def test_contorno_conta_como_dentro(self):
        for ponto in QUADRADO + [(2, 0), (4, 2), (2, 4), (0, 2)]:
            with self.subTest(ponto=ponto):
                self.assertTrue(ponto_no_contorno(ponto, QUADRADO))
                self.assertTrue(ponto_em_poligono(ponto, QUADRADO))

    def test_prolongamento_de_um_lado_nao_e_contorno(self):
        self.assertFalse(ponto_no_contorno((5, 0), QUADRADO))
        self.assertFalse(ponto_no_contorno((5, 5), CONCAVO))
        self.assertFalse(ponto_no_contorno((2, 2), QUADRADO))

    def test_sentido_e_vertice_inicial_nao_importam(self):
        for vertices in (CONCAVO, CONCAVO[::-1]):
            for i in range(len(vertices)):
                girado = vertices[i:] + vertices[:i]
                with self.subTest(vertices=girado):
                    self.assertTrue(ponto_em_poligono((1, 2), girado))
                    self.assertFalse(ponto_em_poligono((2, 3), girado))

    def test_coordenadas_negativas(self):
        vertices = [(-5, -5), (-1, -5), (-3, -1)]
        self.assertTrue(ponto_em_poligono((-3, -3), vertices))
        self.assertFalse(ponto_em_poligono((-5, -2), vertices))

    def test_vertices_duplicados(self):
        vertices = [(0, 0), (4, 0), (4, 0), (4, 4), (0, 4), (0, 0)]
        self.assertTrue(ponto_em_poligono((2, 2), vertices))
        self.assertFalse(ponto_em_poligono((5, 0), vertices))

    def test_menos_de_tres_vertices(self):
        for vertices in ([], [(0, 0)], [(0, 0), (1, 1)]):
            with self.subTest(vertices=vertices):
                with self.assertRaises(ValueError):
                    ponto_em_poligono((0, 0), vertices)
                with self.assertRaises(ValueError):
                    ponto_no_contorno((0, 0), vertices)


if __name__ == "__main__":
    unittest.main()
