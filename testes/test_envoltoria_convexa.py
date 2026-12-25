import random
import unittest

from algoritmos.envoltoria_convexa import envoltoria_convexa


def produto_vetorial(a, b, p):
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


class TestEnvoltoriaConvexa(unittest.TestCase):
    def test_descarta_pontos_internos(self):
        pontos = [(2, 2), (0, 0), (4, 4), (1, 3), (4, 0), (0, 4)]
        self.assertEqual(envoltoria_convexa(pontos), [(0, 0), (4, 0), (4, 4), (0, 4)])

    def test_triangulo_em_sentido_horario(self):
        self.assertEqual(
            envoltoria_convexa([(0, 0), (1, 3), (4, 0)]), [(0, 0), (4, 0), (1, 3)]
        )

    def test_sem_pontos(self):
        self.assertEqual(envoltoria_convexa([]), [])

    def test_um_e_dois_pontos(self):
        self.assertEqual(envoltoria_convexa([(3, 5)]), [(3, 5)])
        self.assertEqual(envoltoria_convexa([(3, 5), (1, 2)]), [(1, 2), (3, 5)])

    def test_pontos_repetidos(self):
        self.assertEqual(envoltoria_convexa([(1, 1)] * 4), [(1, 1)])
        self.assertEqual(
            envoltoria_convexa([(0, 0), (2, 0), (0, 0), (0, 2), (2, 0)]),
            [(0, 0), (2, 0), (0, 2)],
        )

    def test_pontos_colineares(self):
        self.assertEqual(envoltoria_convexa([(2, 2), (0, 0), (3, 3), (1, 1)]), [(0, 0), (3, 3)])
        self.assertEqual(envoltoria_convexa([(1, 5), (1, -2), (1, 0)]), [(1, -2), (1, 5)])

    def test_ponto_no_meio_do_lado_fica_de_fora(self):
        pontos = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
        self.assertEqual(envoltoria_convexa(pontos), [(0, 0), (2, 0), (2, 2), (0, 2)])

    def test_coordenadas_negativas_e_fracionarias(self):
        pontos = [(-1.5, 0), (0, -1.5), (1.5, 0), (0, 1.5), (0.25, -0.25)]
        self.assertEqual(
            envoltoria_convexa(pontos), [(-1.5, 0), (0, -1.5), (1.5, 0), (0, 1.5)]
        )

    def test_nao_altera_a_entrada_e_aceita_gerador(self):
        pontos = [(2, 0), (0, 0), (1, 2)]
        esperado = [(0, 0), (2, 0), (1, 2)]
        self.assertEqual(envoltoria_convexa(pontos), esperado)
        self.assertEqual(pontos, [(2, 0), (0, 0), (1, 2)])
        self.assertEqual(envoltoria_convexa(p for p in pontos), esperado)

    def test_propriedades_com_pontos_aleatorios(self):
        gerador = random.Random(42)
        for _ in range(100):
            pontos = [(gerador.randint(-10, 10), gerador.randint(-10, 10)) for _ in range(30)]
            vertices = envoltoria_convexa(pontos)
            self.assertGreaterEqual(len(vertices), 3)
            self.assertLessEqual(set(vertices), set(pontos))
            for i, a in enumerate(vertices):
                b = vertices[(i + 1) % len(vertices)]
                for p in set(pontos) - {a, b}:
                    # Nenhum ponto fica à direita de um lado, e nenhum outro
                    # vértice fica sobre a reta que o contém.
                    lado = produto_vetorial(a, b, p)
                    self.assertGreaterEqual(lado, 0)
                    if p in vertices:
                        self.assertGreater(lado, 0)

    def test_coordenadas_invalidas(self):
        for invalida in (float("inf"), float("-inf"), float("nan")):
            with self.subTest(invalida=invalida), self.assertRaises(ValueError):
                envoltoria_convexa([(0, 0), (1, invalida), (2, 0)])


if __name__ == "__main__":
    unittest.main()
