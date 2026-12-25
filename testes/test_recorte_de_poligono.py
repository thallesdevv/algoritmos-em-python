import random
import unittest
from math import cos, pi, sin

from algoritmos.area_de_poligono import area_de_poligono
from algoritmos.recorte_de_poligono import recorte_de_poligono

QUADRADO = [(0, 0), (4, 0), (4, 4), (0, 4)]


class TestRecorteDePoligono(unittest.TestCase):
    def test_sobreposicao_parcial(self):
        resultado = recorte_de_poligono([(2, 2), (6, 2), (6, 6), (2, 6)], QUADRADO)
        self.assertEqual(set(resultado), {(2, 2), (4, 2), (4, 4), (2, 4)})
        self.assertEqual(len(resultado), 4)

    def test_poligono_dentro_da_regiao_nao_muda(self):
        triangulo = [(1, 1), (3, 1), (2, 3)]
        self.assertEqual(recorte_de_poligono(triangulo, QUADRADO), triangulo)

    def test_poligono_igual_a_regiao(self):
        self.assertEqual(recorte_de_poligono(QUADRADO, QUADRADO), QUADRADO)

    def test_regiao_dentro_do_poligono(self):
        grande = [(-10, -10), (10, -10), (10, 10), (-10, 10)]
        resultado = recorte_de_poligono(grande, QUADRADO)
        self.assertEqual(len(resultado), 4)
        self.assertAlmostEqual(area_de_poligono(resultado), 16)

    def test_sem_area_em_comum(self):
        casos = {
            "separados": [(5, 5), (6, 5), (6, 6)],
            "lado em comum": [(4, 0), (8, 0), (8, 4), (4, 4)],
            "vértice em comum": [(4, 4), (6, 4), (6, 6)],
        }
        for nome, poligono in casos.items():
            with self.subTest(nome):
                self.assertEqual(recorte_de_poligono(poligono, QUADRADO), [])

    def test_canto_cortado_vira_octogono(self):
        losango = [(2, -1), (5, 2), (2, 5), (-1, 2)]
        resultado = recorte_de_poligono(losango, QUADRADO)
        self.assertEqual(len(resultado), 8)
        # Do quadrado de área 16 saem 4 triângulos de área 1/2.
        self.assertAlmostEqual(area_de_poligono(resultado), 14)

    def test_sentido_da_regiao_nao_importa(self):
        triangulo = [(1, 1), (7, 1), (1, 7)]
        area = area_de_poligono(recorte_de_poligono(triangulo, QUADRADO))
        inverso = area_de_poligono(recorte_de_poligono(triangulo, QUADRADO[::-1]))
        self.assertAlmostEqual(area, 9)
        self.assertAlmostEqual(inverso, 9)

    def test_mantem_o_sentido_do_poligono(self):
        horario = [(1, 2), (5, 2), (5, 1), (1, 1)]
        self.assertEqual(
            recorte_de_poligono(horario, QUADRADO), [(1, 2), (4, 2), (4, 1), (1, 1)]
        )

    def test_poligono_nao_convexo_separado_em_dois(self):
        # Um "U" cujas pontas entram na região e cuja base fica de fora.
        letra_u = [(0, -2), (4, -2), (4, 2), (3, 2), (3, -1), (1, -1), (1, 2), (0, 2)]
        resultado = recorte_de_poligono(letra_u, QUADRADO)
        self.assertAlmostEqual(area_de_poligono(resultado), 4)

    def test_coordenadas_negativas(self):
        regiao = [(-4, -4), (-1, -4), (-1, -1), (-4, -1)]
        resultado = recorte_de_poligono([(-2, -2), (3, -2), (3, 3), (-2, 3)], regiao)
        self.assertAlmostEqual(area_de_poligono(resultado), 1)

    def test_regiao_com_vertices_colineares_e_repetidos(self):
        regiao = [(0, 0), (0.1, 0.1), (0.2, 0.2), (0.3, 0.3), (0.3, 0.3), (0, 0.3)]
        poligono = [(0, 0), (1, 0), (1, 1), (0, 1)]
        resultado = recorte_de_poligono(poligono, regiao)
        self.assertAlmostEqual(area_de_poligono(resultado), 0.045)

    def test_nao_altera_as_entradas(self):
        poligono, regiao = [(1, 1), (9, 1), (1, 9)], QUADRADO[::-1]
        copias = list(poligono), list(regiao)
        recorte_de_poligono(poligono, regiao)
        self.assertEqual((poligono, regiao), copias)

    def test_recorte_de_convexos_e_simetrico(self):
        gerador = random.Random(42)

        def convexo_aleatorio():
            # Pontos sobre um círculo, em ordem de ângulo, formam um polígono convexo.
            x, y, raio = (gerador.uniform(1, 3) for _ in range(3))
            angulos = sorted(gerador.uniform(0, 2 * pi) for _ in range(6))
            return [(x + raio * cos(t), y + raio * sin(t)) for t in angulos]

        for _ in range(200):
            a, b = convexo_aleatorio(), convexo_aleatorio()
            areas = [
                area_de_poligono(recorte) if recorte else 0
                for recorte in (recorte_de_poligono(a, b), recorte_de_poligono(b, a))
            ]
            self.assertAlmostEqual(areas[0], areas[1])

    def test_poucos_vertices(self):
        for vertices in ([], [(0, 0)], [(0, 0), (1, 1)]):
            with self.subTest(vertices=vertices):
                with self.assertRaises(ValueError):
                    recorte_de_poligono(vertices, QUADRADO)
                with self.assertRaises(ValueError):
                    recorte_de_poligono(QUADRADO, vertices)

    def test_regiao_invalida(self):
        casos = {
            "não convexa": [(0, 0), (4, 0), (1, 1), (0, 4)],
            "área nula": [(0, 0), (1, 1), (2, 2)],
            "estrela": [(0, 3), (-2, -3), (3, 1), (-3, 1), (2, -3)],
        }
        for nome, regiao in casos.items():
            with self.subTest(nome):
                with self.assertRaises(ValueError):
                    recorte_de_poligono(QUADRADO, regiao)

    def test_coordenadas_nao_finitas(self):
        for valor in (float("inf"), float("nan")):
            with self.subTest(valor=valor):
                invalido = [(0, 0), (valor, 0), (1, 1)]
                with self.assertRaises(ValueError):
                    recorte_de_poligono(invalido, QUADRADO)
                with self.assertRaises(ValueError):
                    recorte_de_poligono(QUADRADO, invalido)


if __name__ == "__main__":
    unittest.main()
