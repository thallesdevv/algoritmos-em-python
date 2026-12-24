import unittest
from math import inf, nan

from algoritmos.bellman_ford import bellman_ford
from algoritmos.floyd_warshall import caminho_minimo, floyd_warshall

GRAFO = {
    1: {2: 3, 3: 8, 5: -4},
    2: {4: 1, 5: 7},
    3: {2: 4},
    4: {1: 2, 3: -5},
    5: {4: 6},
}


class TestFloydWarshall(unittest.TestCase):
    def test_todos_os_pares(self):
        self.assertEqual(
            floyd_warshall(GRAFO),
            {
                1: {1: 0, 2: 1, 3: -3, 4: 2, 5: -4},
                2: {1: 3, 2: 0, 3: -4, 4: 1, 5: -1},
                3: {1: 7, 2: 4, 3: 0, 4: 5, 5: 3},
                4: {1: 2, 2: -1, 3: -5, 4: 0, 5: -2},
                5: {1: 8, 2: 5, 3: 1, 4: 6, 5: 0},
            },
        )

    def test_concorda_com_bellman_ford(self):
        custos = floyd_warshall(GRAFO)
        for origem in GRAFO:
            self.assertEqual(custos[origem], bellman_ford(GRAFO, origem))

    def test_grafo_vazio(self):
        self.assertEqual(floyd_warshall({}), {})

    def test_um_vertice(self):
        self.assertEqual(floyd_warshall({"a": {}}), {"a": {"a": 0}})

    def test_pares_sem_caminho_ficam_de_fora(self):
        self.assertEqual(
            floyd_warshall({"a": {"b": 2}, "c": {}}),
            {"a": {"a": 0, "b": 2}, "b": {"b": 0}, "c": {"c": 0}},
        )

    def test_laco_positivo_e_ignorado(self):
        self.assertEqual(floyd_warshall({1: {1: 5}}), {1: {1: 0}})

    def test_laco_negativo(self):
        with self.assertRaises(ValueError):
            floyd_warshall({1: {1: -1}})

    def test_ciclo_negativo_em_parte_isolada(self):
        with self.assertRaises(ValueError):
            floyd_warshall({"a": {"b": 1}, "x": {"y": 1}, "y": {"z": 1}, "z": {"x": -3}})

    def test_ciclo_de_peso_zero(self):
        grafo = {1: {2: 1}, 2: {1: -1, 3: 4}}
        self.assertEqual(floyd_warshall(grafo)[1], {1: 0, 2: 1, 3: 5})
        self.assertEqual(caminho_minimo(grafo, 1, 3), (5, [1, 2, 3]))

    def test_pesos_invalidos(self):
        for peso in (nan, inf, -inf):
            with self.subTest(peso=peso), self.assertRaises(ValueError):
                floyd_warshall({1: {2: peso}})

    def test_nao_altera_o_grafo(self):
        grafo = {"a": {"b": 1}, "b": {"c": 1}}
        floyd_warshall(grafo)
        self.assertEqual(grafo, {"a": {"b": 1}, "b": {"c": 1}})


class TestCaminhoMinimo(unittest.TestCase):
    def test_caminho_com_varias_paradas(self):
        self.assertEqual(caminho_minimo(GRAFO, 1, 2), (1, [1, 5, 4, 3, 2]))

    def test_origem_igual_ao_destino(self):
        self.assertEqual(caminho_minimo(GRAFO, 3, 3), (0, [3]))

    def test_sem_caminho(self):
        self.assertIsNone(caminho_minimo({"a": {"b": 1}}, "b", "a"))

    def test_vertice_inexistente(self):
        for origem, destino in ((1, 99), (99, 1)):
            with self.subTest(origem=origem), self.assertRaises(ValueError):
                caminho_minimo(GRAFO, origem, destino)


if __name__ == "__main__":
    unittest.main()
