import unittest

from algoritmos.bellman_ford import bellman_ford, caminho_minimo

GRAFO = {
    "s": {"t": 6, "y": 7},
    "t": {"x": 5, "y": 8, "z": -4},
    "x": {"t": -2},
    "y": {"x": -3, "z": 9},
    "z": {"s": 2, "x": 7},
}


class TestBellmanFord(unittest.TestCase):
    def test_pesos_negativos(self):
        self.assertEqual(
            bellman_ford(GRAFO, "s"), {"s": 0, "t": 2, "x": 4, "y": 7, "z": -2}
        )

    def test_um_vertice(self):
        self.assertEqual(bellman_ford({"a": {}}, "a"), {"a": 0})

    def test_arestas_na_pior_ordem(self):
        # Cada rodada só alcança mais um vértice, o que exige V - 1 rodadas.
        grafo = {4: {5: -1}, 3: {4: -1}, 2: {3: -1}, 1: {2: -1}}
        self.assertEqual(bellman_ford(grafo, 1), {1: 0, 2: -1, 3: -2, 4: -3, 5: -4})

    def test_omite_vertices_inalcancaveis(self):
        self.assertEqual(bellman_ford({1: {2: -1}, 3: {1: 1}}, 1), {1: 0, 2: -1})

    def test_vertice_sem_chave_propria(self):
        self.assertEqual(bellman_ford({1: {2: 5}}, 2), {2: 0})

    def test_ciclo_de_peso_zero(self):
        self.assertEqual(bellman_ford({1: {2: 3}, 2: {1: -3}}, 1), {1: 0, 2: 3})

    def test_ciclo_negativo(self):
        for grafo in ({1: {2: 1}, 2: {3: -2}, 3: {2: 1}}, {1: {1: -1}}):
            with self.subTest(grafo=grafo), self.assertRaises(ValueError):
                bellman_ford(grafo, 1)

    def test_ciclo_negativo_fora_do_alcance(self):
        grafo = {1: {2: 4}, 3: {4: -1}, 4: {3: -1, 1: 1}}
        self.assertEqual(bellman_ford(grafo, 1), {1: 0, 2: 4})

    def test_peso_invalido(self):
        for peso in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(peso=peso), self.assertRaises(ValueError):
                bellman_ford({1: {2: peso}}, 1)

    def test_grafo_vazio_ou_origem_inexistente(self):
        with self.assertRaises(ValueError):
            bellman_ford({}, 1)
        with self.assertRaises(ValueError):
            bellman_ford({1: {2: 1}}, 9)


class TestCaminhoMinimo(unittest.TestCase):
    def test_caminho_com_pesos_negativos(self):
        self.assertEqual(caminho_minimo(GRAFO, "s", "z"), (-2, ["s", "y", "x", "t", "z"]))

    def test_origem_igual_ao_destino(self):
        self.assertEqual(caminho_minimo({1: {2: 3}, 2: {1: -3}}, 1, 1), (0, [1]))

    def test_respeita_direcao_das_arestas(self):
        self.assertEqual(caminho_minimo({1: {2: -3}}, 1, 2), (-3, [1, 2]))
        self.assertIsNone(caminho_minimo({1: {2: -3}}, 2, 1))

    def test_entradas_invalidas(self):
        for origem, destino in ((1, 9), (9, 1)):
            with self.subTest(origem=origem), self.assertRaises(ValueError):
                caminho_minimo({1: {}}, origem, destino)
        with self.assertRaises(ValueError):
            caminho_minimo({1: {2: 1}, 2: {1: -2}}, 1, 2)


if __name__ == "__main__":
    unittest.main()
