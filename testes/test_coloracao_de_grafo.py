import random
import unittest
from itertools import product

from algoritmos.coloracao_de_grafo import (
    coloracao_minima,
    colorir_grafo,
    numero_cromatico,
)


def _forca_bruta(grafo, quantidade):
    """Testa todas as colorações possíveis. Os vértices são 0, 1, ..., n - 1."""
    return any(
        all(cores[a] != cores[b] for a in grafo for b in grafo[a])
        for cores in product(range(quantidade), repeat=len(grafo))
    )


class TestColoracaoDeGrafo(unittest.TestCase):
    def _verificar(self, grafo, cores, quantidade):
        vertices = set(grafo).union(*grafo.values())
        self.assertEqual(set(cores), vertices)
        self.assertTrue(all(0 <= cor < quantidade for cor in cores.values()))
        for vertice, vizinhos in grafo.items():
            for vizinho in vizinhos:
                self.assertNotEqual(cores[vertice], cores[vizinho])

    def test_grafo_vazio(self):
        self.assertEqual(colorir_grafo({}, 0), {})
        self.assertEqual(coloracao_minima({}), {})
        self.assertEqual(numero_cromatico({}), 0)

    def test_um_vertice(self):
        self.assertIsNone(colorir_grafo({"a": []}, 0))
        self.assertEqual(colorir_grafo({"a": []}, 1), {"a": 0})
        self.assertEqual(numero_cromatico({"a": []}), 1)

    def test_vertices_sem_arestas_usam_uma_cor(self):
        self.assertEqual(coloracao_minima({1: [], 2: [], 3: []}), {1: 0, 2: 0, 3: 0})

    def test_ciclos_par_e_impar(self):
        for tamanho in range(3, 12):
            grafo = {i: [(i + 1) % tamanho] for i in range(tamanho)}
            with self.subTest(tamanho=tamanho):
                self.assertEqual(numero_cromatico(grafo), 2 + tamanho % 2)

    def test_grafo_completo_precisa_de_uma_cor_por_vertice(self):
        grafo = {i: [j for j in range(7) if j != i] for i in range(7)}
        self.assertIsNone(colorir_grafo(grafo, 6))
        self._verificar(grafo, colorir_grafo(grafo, 7), 7)

    def test_grafo_de_petersen(self):
        grafo = {i: [(i + 1) % 5, i + 5] for i in range(5)}
        grafo.update({i + 5: [(i + 2) % 5 + 5] for i in range(5)})
        self.assertIsNone(colorir_grafo(grafo, 2))
        self._verificar(grafo, colorir_grafo(grafo, 3), 3)

    def test_grafo_de_grotzsch_sem_triangulos_precisa_de_quatro_cores(self):
        # Construção de Mycielski a partir de um ciclo de 5 vértices.
        grafo = {i: [(i + 1) % 5] for i in range(5)}
        grafo.update({i + 5: [(i - 1) % 5, (i + 1) % 5, 10] for i in range(5)})
        self.assertIsNone(colorir_grafo(grafo, 3))
        self._verificar(grafo, coloracao_minima(grafo), 4)

    def test_partes_desconexas(self):
        grafo = {1: [2, 3], 2: [3], "a": ["b"], "z": []}
        self._verificar(grafo, coloracao_minima(grafo), 3)
        self.assertEqual(numero_cromatico(grafo), 3)

    def test_arestas_repetidas_e_vizinho_nao_declarado(self):
        grafo = {1: [2, 2], 2: [1]}
        self._verificar(grafo, coloracao_minima(grafo), 2)
        self.assertEqual(set(coloracao_minima({1: [2]})), {1, 2})

    def test_cores_de_sobra(self):
        grafo = {1: [2], 2: [3]}
        self._verificar(grafo, colorir_grafo(grafo, 10), 10)

    def test_caminho_longo_nao_estoura_a_recursao(self):
        grafo = {i: [i + 1] for i in range(1200)}
        self._verificar(grafo, colorir_grafo(grafo, 2), 2)

    def test_nao_altera_o_grafo(self):
        grafo = {1: [2], 2: [3], 3: []}
        coloracao_minima(grafo)
        self.assertEqual(grafo, {1: [2], 2: [3], 3: []})

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(150):
            n = gerador.randint(1, 6)
            densidade = gerador.random()
            grafo = {
                i: [j for j in range(i + 1, n) if gerador.random() < densidade]
                for i in range(n)
            }
            for quantidade in range(5):
                with self.subTest(grafo=grafo, quantidade=quantidade):
                    cores = colorir_grafo(grafo, quantidade)
                    self.assertEqual(cores is not None, _forca_bruta(grafo, quantidade))
                    if cores is not None:
                        self._verificar(grafo, cores, quantidade)

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            colorir_grafo({1: [2]}, -1)
        with self.assertRaises(ValueError):
            colorir_grafo({1: [1]}, 3)
        with self.assertRaises(ValueError):
            coloracao_minima({1: [2], 2: [2]})


if __name__ == "__main__":
    unittest.main()
