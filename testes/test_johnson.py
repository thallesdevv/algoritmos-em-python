import random
import unittest
from fractions import Fraction
from math import inf, nan

from algoritmos.floyd_warshall import floyd_warshall
from algoritmos.johnson import johnson


class TestJohnson(unittest.TestCase):
    def test_pesos_positivos(self):
        grafo = {"a": {"b": 4, "c": 1}, "b": {"a": 7}, "c": {"b": 2}}
        self.assertEqual(
            johnson(grafo),
            {
                "a": {"a": 0, "b": 3, "c": 1},
                "b": {"a": 7, "b": 0, "c": 8},
                "c": {"a": 9, "b": 2, "c": 0},
            },
        )

    def test_pesos_negativos(self):
        grafo = {
            1: {2: 3, 3: 8, 5: -4},
            2: {4: 1, 5: 7},
            3: {2: 4},
            4: {1: 2, 3: -5},
            5: {4: 6},
        }
        self.assertEqual(
            johnson(grafo),
            {
                1: {1: 0, 2: 1, 3: -3, 4: 2, 5: -4},
                2: {1: 3, 2: 0, 3: -4, 4: 1, 5: -1},
                3: {1: 7, 2: 4, 3: 0, 4: 5, 5: 3},
                4: {1: 2, 2: -1, 3: -5, 4: 0, 5: -2},
                5: {1: 8, 2: 5, 3: 1, 4: 6, 5: 0},
            },
        )

    def test_grafo_vazio(self):
        self.assertEqual(johnson({}), {})

    def test_um_vertice(self):
        self.assertEqual(johnson({"a": {}}), {"a": {"a": 0}})

    def test_pares_sem_caminho_ficam_de_fora(self):
        self.assertEqual(
            johnson({1: {2: -5}, 3: {}}), {1: {1: 0, 2: -5}, 2: {2: 0}, 3: {3: 0}}
        )

    def test_laco_nao_negativo_e_ignorado(self):
        self.assertEqual(johnson({1: {1: 3}, 2: {2: 0}}), {1: {1: 0}, 2: {2: 0}})

    def test_ciclo_de_peso_zero(self):
        self.assertEqual(
            johnson({1: {2: 3}, 2: {1: -3}}), {1: {1: 0, 2: 3}, 2: {1: -3, 2: 0}}
        )

    def test_cadeia_negativa_na_pior_ordem(self):
        # As arestas aparecem de trás para frente, o que exige mais rodadas.
        grafo = {i: {i + 1: -1} for i in range(9, -1, -1)}
        self.assertEqual(johnson(grafo)[0], {i: -i for i in range(11)})

    def test_ciclo_negativo(self):
        casos = (
            {1: {1: -1}},
            {1: {2: 1}, 2: {3: -4}, 3: {1: 2}},
            {"isolado": {}, 1: {2: 1}, 2: {1: -2}},
        )
        for grafo in casos:
            with self.subTest(grafo=grafo), self.assertRaises(ValueError):
                johnson(grafo)

    def test_peso_invalido(self):
        for peso in (nan, inf, -inf):
            with self.subTest(peso=peso), self.assertRaises(ValueError):
                johnson({1: {2: peso}})

    def test_fracoes_e_vertices_nao_comparaveis(self):
        grafo = {"a": {1: Fraction(1, 3), None: Fraction(1, 3)}, 1: {None: Fraction(-1, 2)}}
        self.assertEqual(johnson(grafo)["a"], {"a": 0, 1: Fraction(1, 3), None: Fraction(-1, 6)})

    def test_nao_altera_a_entrada(self):
        grafo = {1: {2: -1}}
        johnson(grafo)
        self.assertEqual(grafo, {1: {2: -1}})

    def test_coincide_com_floyd_warshall(self):
        sorteio = random.Random(42)
        com_ciclo = sem_ciclo = 0
        for _ in range(300):
            n = sorteio.randint(1, 8)
            grafo = {
                i: {j: sorteio.randint(-2, 9) for j in range(n) if sorteio.random() < 0.35}
                for i in range(n)
            }
            try:
                esperado = floyd_warshall(grafo)
            except ValueError:
                com_ciclo += 1
                with self.assertRaises(ValueError):
                    johnson(grafo)
            else:
                sem_ciclo += 1
                self.assertEqual(johnson(grafo), esperado)
        self.assertGreater(com_ciclo, 0)
        self.assertGreater(sem_ciclo, 0)


if __name__ == "__main__":
    unittest.main()
