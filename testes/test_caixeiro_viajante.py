import random
import unittest
from itertools import permutations
from math import inf, nan

from algoritmos.caixeiro_viajante import caixeiro_viajante


def custo_da_rota(distancias, rota):
    return sum(distancias[a][b] for a, b in zip(rota, rota[1:]))


def forca_bruta(distancias):
    outras = range(1, len(distancias))
    return min(custo_da_rota(distancias, (0, *p, 0)) for p in permutations(outras))


class TestCaixeiroViajante(unittest.TestCase):
    def test_exemplo_simetrico(self):
        distancias = [
            [0, 10, 15, 20],
            [10, 0, 35, 25],
            [15, 35, 0, 30],
            [20, 25, 30, 0],
        ]
        custo, rota = caixeiro_viajante(distancias)
        self.assertEqual(custo, 80)
        self.assertEqual(custo_da_rota(distancias, rota), 80)

    def test_matriz_assimetrica(self):
        distancias = [[0, 1, 9], [9, 0, 2], [3, 9, 0]]
        self.assertEqual(caixeiro_viajante(distancias), (6, [0, 1, 2, 0]))

    def test_uma_cidade(self):
        self.assertEqual(caixeiro_viajante([[0]]), (0, [0]))

    def test_duas_cidades(self):
        self.assertEqual(caixeiro_viajante([[0, 4], [7, 0]]), (11, [0, 1, 0]))

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for n in range(2, 8):
            for _ in range(10):
                distancias = [
                    [gerador.randint(-5, 30) for _ in range(n)] for _ in range(n)
                ]
                with self.subTest(distancias=distancias):
                    custo, rota = caixeiro_viajante(distancias)
                    self.assertEqual(custo, forca_bruta(distancias))
                    self.assertEqual(custo_da_rota(distancias, rota), custo)
                    self.assertEqual((rota[0], rota[-1]), (0, 0))
                    self.assertCountEqual(rota[:-1], range(n))

    def test_distancias_iguais(self):
        custo, rota = caixeiro_viajante([[1] * 5 for _ in range(5)])
        self.assertEqual(custo, 5)
        self.assertCountEqual(rota[:-1], range(5))

    def test_evita_caminho_inexistente(self):
        distancias = [[0, inf, 1], [1, 0, inf], [inf, 1, 0]]
        self.assertEqual(caixeiro_viajante(distancias), (3, [0, 2, 1, 0]))

    def test_sem_ciclo_possivel(self):
        distancias = [[0, 1, 1], [inf, 0, 1], [inf, 1, 0]]
        self.assertEqual(caixeiro_viajante(distancias), (inf, []))

    def test_nao_altera_a_entrada(self):
        distancias = [[0, 4], [7, 0]]
        caixeiro_viajante(distancias)
        self.assertEqual(distancias, [[0, 4], [7, 0]])

    def test_entradas_invalidas(self):
        for distancias in ([], [[0, 1]], [[0, 1], [1]], [[0, nan], [1, 0]], [[0, -inf], [1, 0]]):
            with self.subTest(distancias=distancias):
                with self.assertRaises(ValueError):
                    caixeiro_viajante(distancias)


if __name__ == "__main__":
    unittest.main()
