import random
import unittest

from algoritmos.hopcroft_karp import hopcroft_karp


def tamanho_por_forca_bruta(grafo):
    """Tamanho do emparelhamento máximo, testando todas as escolhas."""
    vertices = list(grafo)

    def melhor(indice, usados):
        if indice == len(vertices):
            return 0
        resultado = melhor(indice + 1, usados)
        for vizinho in grafo[vertices[indice]]:
            if vizinho not in usados:
                resultado = max(resultado, 1 + melhor(indice + 1, usados | {vizinho}))
        return resultado

    return melhor(0, frozenset())


class TestHopcroftKarp(unittest.TestCase):
    def verificar(self, grafo, tamanho):
        pares = hopcroft_karp(grafo)
        self.assertEqual(len(pares), tamanho)
        self.assertEqual(len(set(pares.values())), tamanho)
        for esquerdo, direito in pares.items():
            self.assertIn(direito, grafo[esquerdo])

    def test_emparelhamento_perfeito(self):
        grafo = {"a": [1, 2], "b": [1], "c": [2, 3]}
        self.assertEqual(hopcroft_karp(grafo), {"a": 2, "b": 1, "c": 3})

    def test_disputa_pelo_mesmo_vertice(self):
        self.verificar({"a": [1], "b": [1], "c": [1]}, 1)

    def test_lados_de_tamanhos_diferentes(self):
        self.verificar({"a": [1, 2, 3, 4], "b": [1, 2, 3, 4]}, 2)

    def test_grafo_vazio(self):
        self.assertEqual(hopcroft_karp({}), {})

    def test_uma_aresta(self):
        self.assertEqual(hopcroft_karp({"a": [1]}), {"a": 1})

    def test_vertices_sem_vizinhos(self):
        self.assertEqual(hopcroft_karp({"a": [], "b": [-1], "c": []}), {"b": -1})

    def test_arestas_repetidas(self):
        self.verificar({"a": [1, 1, 1], "b": [1, 1, 2, 2]}, 2)

    def test_none_como_vertice(self):
        self.assertEqual(hopcroft_karp({None: [1, 2], "b": [1]}), {None: 2, "b": 1})

    def test_vertice_dos_dois_lados(self):
        with self.assertRaises(ValueError):
            hopcroft_karp({"a": ["b"], "b": ["a"]})
        with self.assertRaises(ValueError):
            hopcroft_karp({"a": ["a"]})

    def test_nao_altera_a_entrada(self):
        grafo = {"a": [1, 2], "b": [1]}
        hopcroft_karp(grafo)
        self.assertEqual(grafo, {"a": [1, 2], "b": [1]})

    def test_aceita_iteradores(self):
        self.assertEqual(len(hopcroft_karp({"a": iter([1, 2]), "b": iter([1])})), 2)

    def test_caminho_aumentante_longo(self):
        # O último vértice só entra se todos os outros trocarem de par.
        n = 3000
        grafo = {("e", i): [("d", i), ("d", i + 1)] for i in range(n)}
        grafo["ultimo"] = [("d", 0)]
        self.verificar(grafo, n + 1)

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(300):
            direita = gerador.randint(1, 6)
            densidade = gerador.random()
            grafo = {
                f"e{i}": [j for j in range(direita) if gerador.random() < densidade]
                for i in range(gerador.randint(1, 6))
            }
            with self.subTest(grafo=grafo):
                self.verificar(grafo, tamanho_por_forca_bruta(grafo))


if __name__ == "__main__":
    unittest.main()
