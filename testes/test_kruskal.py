import random
import unittest
from itertools import combinations

from algoritmos.kruskal import kruskal
from algoritmos.union_find import UnionFind


def custo_por_forca_bruta(vertices, arestas):
    """Menor custo entre todas as combinações de arestas que formam uma árvore."""
    custos = []
    for combinacao in combinations(arestas, len(vertices) - 1):
        grupos = UnionFind(vertices)
        if all([grupos.unir(a, b) for a, b, _ in combinacao]):
            custos.append(sum(peso for _, _, peso in combinacao))
    return min(custos)


class TestKruskal(unittest.TestCase):
    def test_descarta_aresta_que_fecha_ciclo(self):
        grafo = {"a": {"b": 1, "c": 3}, "b": {"c": 2}}
        self.assertEqual(kruskal(grafo), (3, [("a", "b", 1), ("b", "c", 2)]))

    def test_grafo_maior(self):
        grafo = {
            "a": {"b": 7, "d": 5},
            "b": {"c": 8, "d": 9, "e": 7},
            "c": {"e": 5},
            "d": {"e": 15, "f": 6},
            "e": {"f": 8, "g": 9},
            "f": {"g": 11},
        }
        custo, arestas = kruskal(grafo)
        self.assertEqual(custo, 39)
        self.assertEqual(len(arestas), 6)

    def test_grafo_vazio(self):
        self.assertEqual(kruskal({}), (0, []))

    def test_um_vertice(self):
        self.assertEqual(kruskal({"a": {}}), (0, []))

    def test_grafo_desconexo_gera_floresta(self):
        grafo = {1: {2: 5}, 3: {4: 7}, 5: {}}
        self.assertEqual(kruskal(grafo), (12, [(1, 2, 5), (3, 4, 7)]))

    def test_aresta_declarada_nos_dois_vertices(self):
        grafo = {1: {2: 4, 3: 1}, 2: {1: 4, 3: 2}, 3: {1: 1, 2: 2}}
        self.assertEqual(kruskal(grafo), (3, [(1, 3, 1), (2, 3, 2)]))

    def test_pesos_iguais_seguem_a_ordem_do_grafo(self):
        grafo = {1: {2: 1, 3: 1}, 2: {3: 1}}
        self.assertEqual(kruskal(grafo), (2, [(1, 2, 1), (1, 3, 1)]))

    def test_pesos_negativos(self):
        grafo = {1: {2: -3, 3: 2}, 2: {3: -1}}
        self.assertEqual(kruskal(grafo), (-4, [(1, 2, -3), (2, 3, -1)]))

    def test_ignora_laco(self):
        self.assertEqual(kruskal({1: {1: -5, 2: 3}}), (3, [(1, 2, 3)]))

    def test_vertices_nao_comparaveis_entre_si(self):
        grafo = {"a": {1: 2, None: 2}}
        self.assertEqual(kruskal(grafo), (4, [("a", 1, 2), ("a", None, 2)]))

    def test_nao_altera_o_grafo(self):
        grafo = {1: {2: 5}, 2: {3: 1}}
        kruskal(grafo)
        self.assertEqual(grafo, {1: {2: 5}, 2: {3: 1}})

    def test_pesos_diferentes_para_a_mesma_aresta(self):
        with self.assertRaises(ValueError):
            kruskal({1: {2: 5}, 2: {1: 6}})

    def test_peso_nan(self):
        with self.assertRaises(ValueError):
            kruskal({1: {2: float("nan")}})

    def test_mesmo_custo_da_forca_bruta(self):
        gerador = random.Random(42)
        vertices = range(5)
        for _ in range(30):
            arestas = [
                (a, b, gerador.randint(-5, 10)) for a, b in combinations(vertices, 2)
            ]
            grafo = {vertice: {} for vertice in vertices}
            for a, b, peso in arestas:
                grafo[a][b] = peso
            with self.subTest(grafo=grafo):
                custo, escolhidas = kruskal(grafo)
                self.assertEqual(len(escolhidas), len(vertices) - 1)
                self.assertEqual(custo, custo_por_forca_bruta(vertices, arestas))


if __name__ == "__main__":
    unittest.main()
