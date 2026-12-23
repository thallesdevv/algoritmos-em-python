import unittest

from algoritmos.ordenacao_topologica import ordenacao_topologica


class TestOrdenacaoTopologica(unittest.TestCase):
    def test_respeita_todas_as_arestas(self):
        grafo = {
            5: [2, 0],
            4: [0, 1],
            2: [3],
            3: [1],
            0: [],
            1: [],
        }
        ordem = ordenacao_topologica(grafo)
        self.assertCountEqual(ordem, grafo)
        posicao = {vertice: indice for indice, vertice in enumerate(ordem)}
        for vertice, vizinhos in grafo.items():
            for vizinho in vizinhos:
                with self.subTest(aresta=(vertice, vizinho)):
                    self.assertLess(posicao[vertice], posicao[vizinho])

    def test_ordem_unica(self):
        grafo = {"c": ["d"], "a": ["b", "c", "d"], "b": ["c"], "d": []}
        self.assertEqual(ordenacao_topologica(grafo), ["a", "b", "c", "d"])

    def test_grafo_vazio(self):
        self.assertEqual(ordenacao_topologica({}), [])

    def test_um_vertice(self):
        self.assertEqual(ordenacao_topologica({"a": []}), ["a"])

    def test_vertices_sem_arestas(self):
        self.assertEqual(ordenacao_topologica({2: [], -1: [], 3: []}), [2, -1, 3])

    def test_componentes_desconexos(self):
        self.assertEqual(ordenacao_topologica({1: [2], 3: [4]}), [1, 3, 2, 4])

    def test_vertice_sem_chave_propria(self):
        self.assertEqual(ordenacao_topologica({1: [2]}), [1, 2])

    def test_arestas_duplicadas(self):
        self.assertEqual(ordenacao_topologica({1: [2, 2], 2: [3]}), [1, 2, 3])

    def test_ciclo(self):
        grafos = {
            "laço": {1: [1]},
            "grafo inteiro": {1: [2], 2: [3], 3: [1]},
            "parte do grafo": {0: [1], 1: [2], 2: [1, 3], 3: []},
        }
        for nome, grafo in grafos.items():
            with self.subTest(nome), self.assertRaises(ValueError):
                ordenacao_topologica(grafo)

    def test_nao_altera_o_grafo(self):
        grafo = {1: [2, 3], 2: [3]}
        ordenacao_topologica(grafo)
        self.assertEqual(grafo, {1: [2, 3], 2: [3]})


if __name__ == "__main__":
    unittest.main()
