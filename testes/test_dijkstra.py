import unittest

from algoritmos.dijkstra import caminho_mais_barato, dijkstra

GRAFO = {
    "a": {"b": 7, "c": 9, "f": 14},
    "b": {"c": 10, "d": 15},
    "c": {"d": 11, "f": 2},
    "d": {"e": 6},
    "e": {},
    "f": {"e": 9},
}


class TestDijkstra(unittest.TestCase):
    def test_menores_custos(self):
        self.assertEqual(
            dijkstra(GRAFO, "a"),
            {"a": 0, "b": 7, "c": 9, "d": 20, "e": 20, "f": 11},
        )

    def test_um_vertice(self):
        self.assertEqual(dijkstra({"a": {}}, "a"), {"a": 0})

    def test_ciclo_laco_e_peso_zero(self):
        grafo = {1: {1: 3, 2: 0}, 2: {1: 0, 3: 2}, 3: {1: 1}}
        self.assertEqual(dijkstra(grafo, 1), {1: 0, 2: 0, 3: 2})

    def test_omite_vertices_inalcancaveis(self):
        self.assertEqual(dijkstra({1: {2: 1}, 2: {}, 3: {1: 1}}, 1), {1: 0, 2: 1})

    def test_vertice_sem_chave_propria(self):
        self.assertEqual(dijkstra({1: {2: 5}}, 1), {1: 0, 2: 5})
        self.assertEqual(dijkstra({1: {2: 5}}, 2), {2: 0})

    def test_empate_entre_vertices_nao_comparaveis(self):
        grafo = {"a": {1: 2, "b": 2, None: 2}}
        self.assertEqual(dijkstra(grafo, "a"), {"a": 0, 1: 2, "b": 2, None: 2})

    def test_pesos_fracionarios(self):
        self.assertEqual(
            dijkstra({1: {2: 0.5, 3: 2}, 2: {3: 0.25}}, 1), {1: 0, 2: 0.5, 3: 0.75}
        )

    def test_peso_invalido(self):
        for peso in (-1, float("nan")):
            with self.subTest(peso=peso), self.assertRaises(ValueError):
                dijkstra({1: {2: peso}, 2: {}}, 1)

    def test_peso_negativo_fora_do_alcance(self):
        with self.assertRaises(ValueError):
            dijkstra({1: {}, 2: {3: -1}}, 1)

    def test_grafo_vazio_ou_origem_inexistente(self):
        with self.assertRaises(ValueError):
            dijkstra({}, 1)
        with self.assertRaises(ValueError):
            dijkstra({1: {2: 1}}, 9)


class TestCaminhoMaisBarato(unittest.TestCase):
    def test_prefere_menor_custo_a_menos_arestas(self):
        self.assertEqual(
            caminho_mais_barato(GRAFO, "a", "e"), (20, ["a", "c", "f", "e"])
        )

    def test_origem_igual_ao_destino(self):
        self.assertEqual(caminho_mais_barato({1: {2: 1}, 2: {1: 1}}, 1, 1), (0, [1]))

    def test_respeita_direcao_das_arestas(self):
        self.assertEqual(caminho_mais_barato({1: {2: 3}}, 1, 2), (3, [1, 2]))
        self.assertIsNone(caminho_mais_barato({1: {2: 3}}, 2, 1))

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            caminho_mais_barato({1: {}}, 1, 9)
        with self.assertRaises(ValueError):
            caminho_mais_barato({1: {}}, 9, 1)
        with self.assertRaises(ValueError):
            caminho_mais_barato({1: {2: -3}}, 1, 2)


if __name__ == "__main__":
    unittest.main()
