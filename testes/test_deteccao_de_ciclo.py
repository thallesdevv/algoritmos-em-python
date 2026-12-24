import unittest
from itertools import combinations, product

from algoritmos.deteccao_de_ciclo import (
    ciclo_dirigido,
    ciclo_nao_dirigido,
    tem_ciclo,
)
from algoritmos.union_find import UnionFind


class TestCicloDirigido(unittest.TestCase):
    def test_ciclo_simples(self):
        self.assertEqual(ciclo_dirigido({1: [2], 2: [3], 3: [1]}), [1, 2, 3, 1])

    def test_ciclo_nao_inclui_o_caminho_ate_ele(self):
        grafo = {"a": ["b"], "b": ["c"], "c": ["d"], "d": ["b"]}
        self.assertEqual(ciclo_dirigido(grafo), ["b", "c", "d", "b"])

    def test_dois_caminhos_para_o_mesmo_vertice(self):
        self.assertIsNone(ciclo_dirigido({1: [2, 3], 2: [4], 3: [4], 4: []}))

    def test_grafo_vazio_e_um_vertice(self):
        self.assertIsNone(ciclo_dirigido({}))
        self.assertIsNone(ciclo_dirigido({1: []}))

    def test_laco(self):
        self.assertEqual(ciclo_dirigido({1: [1]}), [1, 1])

    def test_ida_e_volta(self):
        self.assertEqual(ciclo_dirigido({1: [2], 2: [1]}), [1, 2, 1])

    def test_ciclo_em_parte_isolada(self):
        grafo = {1: [2], 3: [4], 4: [3]}
        self.assertEqual(ciclo_dirigido(grafo), [3, 4, 3])

    def test_vizinho_sem_chave_propria(self):
        self.assertIsNone(ciclo_dirigido({1: [2, 2]}))

    def test_grafo_profundo(self):
        tamanho = 5000
        grafo = {i: [i + 1] for i in range(tamanho)}
        self.assertIsNone(ciclo_dirigido(grafo))
        grafo[tamanho] = [0]
        self.assertEqual(len(ciclo_dirigido(grafo)), tamanho + 2)

    def test_todos_os_grafos_de_tres_vertices(self):
        arestas = list(product(range(3), repeat=2))
        for escolhas in product((False, True), repeat=len(arestas)):
            usadas = {a for a, usada in zip(arestas, escolhas) if usada}
            grafo = {v: [b for a, b in arestas if a == v and (a, b) in usadas]
                     for v in range(3)}
            # Sem ciclo, sempre dá para remover um vértice sem saídas.
            restantes = set(grafo)
            while livres := {v for v in restantes if not restantes & set(grafo[v])}:
                restantes -= livres
            with self.subTest(grafo=grafo):
                ciclo = ciclo_dirigido(grafo)
                self.assertEqual(ciclo is not None, bool(restantes))
                if ciclo is not None:
                    self.assertEqual(ciclo[0], ciclo[-1])
                    self.assertTrue(set(zip(ciclo, ciclo[1:])) <= usadas)


class TestCicloNaoDirigido(unittest.TestCase):
    def test_triangulo_com_cauda(self):
        grafo = {0: [1], 1: [0, 2, 3], 2: [1, 3], 3: [1, 2]}
        self.assertEqual(ciclo_nao_dirigido(grafo), [1, 2, 3, 1])

    def test_arvore(self):
        grafo = {1: [2, 3], 2: [1, 4], 3: [1], 4: [2]}
        self.assertIsNone(ciclo_nao_dirigido(grafo))

    def test_grafo_vazio_e_um_vertice(self):
        self.assertIsNone(ciclo_nao_dirigido({}))
        self.assertIsNone(ciclo_nao_dirigido({1: []}))

    def test_laco(self):
        self.assertEqual(ciclo_nao_dirigido({1: [2], 2: [1, 2]}), [2, 2])

    def test_vizinhos_repetidos_sao_uma_aresta(self):
        self.assertIsNone(ciclo_nao_dirigido({1: [2, 2], 2: [1, 1]}))

    def test_aresta_em_apenas_um_vertice(self):
        for grafo in ({1: [2], 2: []}, {1: [2]}):
            with self.subTest(grafo=grafo), self.assertRaises(ValueError):
                ciclo_nao_dirigido(grafo)

    def test_todos_os_grafos_de_quatro_vertices(self):
        arestas = list(combinations(range(4), 2))
        for escolhas in product((False, True), repeat=len(arestas)):
            usadas = [a for a, usada in zip(arestas, escolhas) if usada]
            grafo = {v: [] for v in range(4)}
            conjuntos = UnionFind(range(4))
            esperado = False
            for a, b in usadas:
                grafo[a].append(b)
                grafo[b].append(a)
                esperado |= not conjuntos.unir(a, b)
            with self.subTest(grafo=grafo):
                ciclo = ciclo_nao_dirigido(grafo)
                self.assertEqual(ciclo is not None, esperado)
                if ciclo is not None:
                    self.assertGreaterEqual(len(ciclo), 4)
                    self.assertEqual(ciclo[0], ciclo[-1])
                    self.assertEqual(len(set(ciclo)), len(ciclo) - 1)
                    for a, b in zip(ciclo, ciclo[1:]):
                        self.assertIn(b, grafo[a])


class TestTemCiclo(unittest.TestCase):
    def test_depende_do_tipo_de_grafo(self):
        grafo = {"a": ["b"], "b": ["a"]}
        self.assertTrue(tem_ciclo(grafo))
        self.assertFalse(tem_ciclo(grafo, dirigido=False))


if __name__ == "__main__":
    unittest.main()
