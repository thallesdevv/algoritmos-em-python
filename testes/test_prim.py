import random
import unittest

from algoritmos.kruskal import kruskal
from algoritmos.prim import prim


class TestPrim(unittest.TestCase):
    def test_grafo_conexo(self):
        grafo = {
            "a": {"b": 7, "d": 5},
            "b": {"c": 8, "d": 9, "e": 7},
            "c": {"e": 5},
            "d": {"e": 15, "f": 6},
            "e": {"f": 8, "g": 9},
            "f": {"g": 11},
        }
        custo, arestas = prim(grafo)
        self.assertEqual(custo, 39)
        self.assertEqual(
            arestas,
            [
                ("a", "d", 5),
                ("d", "f", 6),
                ("a", "b", 7),
                ("b", "e", 7),
                ("e", "c", 5),
                ("e", "g", 9),
            ],
        )

    def test_grafo_vazio(self):
        self.assertEqual(prim({}), (0, []))

    def test_um_vertice(self):
        self.assertEqual(prim({"a": {}}), (0, []))

    def test_grafo_desconexo_gera_floresta(self):
        grafo = {1: {2: 3, 3: 1}, 2: {3: 1}, 4: {5: 2}, 6: {}}
        self.assertEqual(prim(grafo), (4, [(1, 3, 1), (3, 2, 1), (4, 5, 2)]))

    def test_aresta_declarada_nos_dois_vertices(self):
        self.assertEqual(prim({1: {2: 5}, 2: {1: 5}}), (5, [(1, 2, 5)]))

    def test_aresta_declarada_so_no_outro_vertice(self):
        self.assertEqual(prim({1: {}, 2: {1: 5}}), (5, [(1, 2, 5)]))

    def test_pesos_negativos(self):
        grafo = {"a": {"b": -2, "c": 3}, "b": {"c": -1}}
        self.assertEqual(prim(grafo), (-3, [("a", "b", -2), ("b", "c", -1)]))

    def test_laco_e_ignorado(self):
        self.assertEqual(prim({1: {1: -10, 2: 4}}), (4, [(1, 2, 4)]))

    def test_empate_com_vertices_nao_comparaveis(self):
        self.assertEqual(
            prim({"a": {1: 2, None: 2}}), (4, [("a", 1, 2), ("a", None, 2)])
        )

    def test_nao_modifica_o_grafo(self):
        grafo = {1: {2: 5}, 3: {1: 2}}
        prim(grafo)
        self.assertEqual(grafo, {1: {2: 5}, 3: {1: 2}})

    def test_mesmo_custo_que_kruskal(self):
        gerador = random.Random(42)
        for _ in range(100):
            total = gerador.randint(1, 10)
            grafo = {vertice: {} for vertice in range(total)}
            for a in range(total):
                for b in range(a + 1, total):
                    if gerador.random() < 0.4:
                        grafo[a][b] = gerador.randint(-5, 20)
            custo, arestas = prim(grafo)
            custo_kruskal, arestas_kruskal = kruskal(grafo)
            self.assertEqual(custo, custo_kruskal)
            self.assertEqual(len(arestas), len(arestas_kruskal))

    def test_pesos_diferentes_na_mesma_aresta(self):
        with self.assertRaises(ValueError):
            prim({1: {2: 5}, 2: {1: 6}})

    def test_peso_nan(self):
        with self.assertRaises(ValueError):
            prim({1: {2: float("nan")}})


if __name__ == "__main__":
    unittest.main()
