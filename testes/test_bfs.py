import unittest

from algoritmos.bfs import bfs, menor_caminho


class TestBfs(unittest.TestCase):
    def test_visita_em_camadas(self):
        grafo = {1: [2, 3], 2: [4], 3: [5], 4: [6], 5: [], 6: []}
        self.assertEqual(bfs(grafo, 1), [1, 2, 3, 4, 5, 6])

    def test_um_vertice(self):
        self.assertEqual(bfs({"a": []}, "a"), ["a"])

    def test_ciclo_e_laco_nao_repetem_vertices(self):
        self.assertEqual(bfs({1: [1, 2], 2: [3], 3: [1]}, 1), [1, 2, 3])

    def test_arestas_duplicadas(self):
        self.assertEqual(bfs({1: [2, 2], 2: [1, 1]}, 1), [1, 2])

    def test_ignora_componente_desconexo(self):
        self.assertEqual(bfs({1: [2], 2: [1], 3: [4], 4: [3]}, 3), [3, 4])

    def test_vertice_sem_chave_propria(self):
        self.assertEqual(bfs({-1: [-2]}, -1), [-1, -2])
        self.assertEqual(bfs({-1: [-2]}, -2), [-2])

    def test_grafo_vazio_ou_origem_inexistente(self):
        with self.assertRaises(ValueError):
            bfs({}, 1)
        with self.assertRaises(ValueError):
            bfs({1: [2]}, 9)


class TestMenorCaminho(unittest.TestCase):
    def test_escolhe_caminho_com_menos_arestas(self):
        grafo = {"a": ["b", "d"], "b": ["c"], "c": ["e"], "d": ["e"], "e": []}
        self.assertEqual(menor_caminho(grafo, "a", "e"), ["a", "d", "e"])

    def test_origem_igual_ao_destino(self):
        self.assertEqual(menor_caminho({1: [2], 2: [1]}, 1, 1), [1])

    def test_respeita_direcao_das_arestas(self):
        grafo = {1: [2], 2: []}
        self.assertEqual(menor_caminho(grafo, 1, 2), [1, 2])
        self.assertIsNone(menor_caminho(grafo, 2, 1))

    def test_vertices_inexistentes(self):
        with self.assertRaises(ValueError):
            menor_caminho({1: []}, 1, 9)
        with self.assertRaises(ValueError):
            menor_caminho({1: []}, 9, 1)


if __name__ == "__main__":
    unittest.main()
