import unittest

from algoritmos.pagerank import pagerank


class TestPagerank(unittest.TestCase):
    def test_ciclo_divide_igualmente(self):
        for nota in pagerank({1: [2], 2: [3], 3: [1]}).values():
            self.assertAlmostEqual(nota, 1 / 3)

    def test_vertice_sem_saidas(self):
        # Solução exata de a = 0,075 + 0,425 b e b = 1,85 a.
        notas = pagerank({"a": ["b"]})
        self.assertAlmostEqual(notas["a"], 0.075 / 0.21375)
        self.assertAlmostEqual(notas["b"], 1.85 * 0.075 / 0.21375)

    def test_estrela(self):
        # Solução exata de c = 0,0375 + 0,85 * 3f e f = 0,0375 + 0,85 c / 3.
        notas = pagerank({"c": [1, 2, 3], 1: ["c"], 2: ["c"], 3: ["c"]})
        centro = (0.0375 + 2.55 * 0.0375) / (1 - 0.85**2)
        self.assertAlmostEqual(notas["c"], centro)
        for folha in (1, 2, 3):
            self.assertAlmostEqual(notas[folha], (1 - centro) / 3)

    def test_satisfaz_a_equacao_e_soma_um(self):
        grafo = {0: [1, 2], 1: [2], 2: [0], 3: [2, 4], 4: []}
        d = 0.7
        notas = pagerank(grafo, amortecimento=d)
        self.assertAlmostEqual(sum(notas.values()), 1)
        for vertice in grafo:
            recebido = notas[4] / 5 + sum(
                notas[u] / len(saidas) for u, saidas in grafo.items() if vertice in saidas
            )
            self.assertAlmostEqual(notas[vertice], (1 - d) / 5 + d * recebido)

    def test_grafo_vazio(self):
        self.assertEqual(pagerank({}), {})

    def test_um_vertice(self):
        self.assertAlmostEqual(pagerank({"a": []})["a"], 1)
        self.assertAlmostEqual(pagerank({"a": ["a"]})["a"], 1)

    def test_sem_arestas(self):
        for nota in pagerank({1: [], 2: [], 3: [], 4: []}).values():
            self.assertAlmostEqual(nota, 0.25)

    def test_arestas_repetidas_contam_uma_vez(self):
        self.assertEqual(
            pagerank({1: [2, 2, 3], 2: [1]}), pagerank({1: [2, 3], 2: [1]})
        )

    def test_amortecimento_zero_ignora_as_arestas(self):
        for nota in pagerank({1: [2], 3: [2]}, amortecimento=0).values():
            self.assertAlmostEqual(nota, 1 / 3)

    def test_nao_altera_o_grafo(self):
        grafo = {1: [2, 2]}
        pagerank(grafo)
        self.assertEqual(grafo, {1: [2, 2]})

    def test_parametros_invalidos(self):
        for amortecimento in (-0.1, 1, 1.5, float("nan")):
            with self.subTest(amortecimento=amortecimento):
                with self.assertRaises(ValueError):
                    pagerank({1: [2]}, amortecimento=amortecimento)
        for tolerancia in (0, -1, float("nan")):
            with self.subTest(tolerancia=tolerancia):
                with self.assertRaises(ValueError):
                    pagerank({1: [2]}, tolerancia=tolerancia)
        with self.assertRaises(ValueError):
            pagerank({1: [2]}, max_iteracoes=0)

    def test_sem_convergencia(self):
        with self.assertRaises(ValueError):
            pagerank({1: [2], 2: [3]}, max_iteracoes=2)


if __name__ == "__main__":
    unittest.main()
