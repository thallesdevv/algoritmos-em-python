import random
import unittest
from itertools import product

from algoritmos.grafo_bipartido import (
    dividir_em_dois_grupos,
    eh_bipartido,
    encontrar_ciclo_impar,
)


def _forca_bruta(grafo):
    """Testa todas as colorações possíveis. Os vértices são 0, 1, ..., n - 1."""
    return any(
        all(cores[a] != cores[b] for a in grafo for b in grafo[a])
        for cores in product((0, 1), repeat=len(grafo))
    )


class TestGrafoBipartido(unittest.TestCase):
    def _verificar_ciclo_impar(self, grafo, ciclo):
        self.assertEqual(len(ciclo) % 2, 1)
        self.assertEqual(len(set(ciclo)), len(ciclo))
        for a, b in zip(ciclo, ciclo[1:] + ciclo[:1]):
            self.assertTrue(b in grafo.get(a, ()) or a in grafo.get(b, ()))

    def test_ciclo_par(self):
        grafo = {1: [2], 2: [3], 3: [4], 4: [1]}
        self.assertTrue(eh_bipartido(grafo))
        self.assertEqual(dividir_em_dois_grupos(grafo), ([1, 3], [2, 4]))
        self.assertIsNone(encontrar_ciclo_impar(grafo))

    def test_ciclo_impar(self):
        grafo = {1: [2], 2: [3], 3: [4], 4: [5], 5: [1]}
        self.assertFalse(eh_bipartido(grafo))
        self.assertIsNone(dividir_em_dois_grupos(grafo))
        self.assertEqual(set(encontrar_ciclo_impar(grafo)), {1, 2, 3, 4, 5})

    def test_ciclo_impar_nao_inclui_o_caminho_ate_ele(self):
        grafo = {"a": ["b"], "b": ["c"], "c": ["d", "e"], "d": ["e"]}
        self.assertEqual(set(encontrar_ciclo_impar(grafo)), {"c", "d", "e"})

    def test_grafo_vazio(self):
        self.assertTrue(eh_bipartido({}))
        self.assertEqual(dividir_em_dois_grupos({}), ([], []))
        self.assertIsNone(encontrar_ciclo_impar({}))

    def test_um_vertice(self):
        self.assertEqual(dividir_em_dois_grupos({1: []}), ([1], []))

    def test_laco_e_um_ciclo_impar(self):
        grafo = {1: [2], 2: [2]}
        self.assertFalse(eh_bipartido(grafo))
        self.assertEqual(encontrar_ciclo_impar(grafo), [2])

    def test_partes_desconexas(self):
        self.assertEqual(
            dividir_em_dois_grupos({1: [2], 3: [4], 5: []}), ([1, 3, 5], [2, 4])
        )

    def test_ciclo_impar_fora_da_primeira_parte(self):
        grafo = {1: [2], 3: [4], 4: [5], 5: [3]}
        self.assertFalse(eh_bipartido(grafo))
        self.assertEqual(set(encontrar_ciclo_impar(grafo)), {3, 4, 5})

    def test_aresta_repetida_ou_declarada_nos_dois_vertices(self):
        self.assertEqual(dividir_em_dois_grupos({-1: [-2, -2]}), ([-1], [-2]))
        self.assertEqual(dividir_em_dois_grupos({-1: [-2], -2: [-1]}), ([-1], [-2]))

    def test_grafo_profundo(self):
        total = 20_001
        caminho = {i: [i + 1] for i in range(total - 1)}
        self.assertTrue(eh_bipartido(caminho))
        ciclo = encontrar_ciclo_impar({**caminho, total - 1: [0]})
        self.assertEqual(len(ciclo), total)

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        resultados = set()
        for _ in range(300):
            n = gerador.randint(1, 8)
            grafo = {i: [j for j in range(n) if gerador.random() < 0.12] for i in range(n)}
            with self.subTest(grafo=grafo):
                esperado = _forca_bruta(grafo)
                resultados.add(esperado)
                self.assertEqual(eh_bipartido(grafo), esperado)
                grupos = dividir_em_dois_grupos(grafo)
                ciclo = encontrar_ciclo_impar(grafo)
                if esperado:
                    self.assertIsNone(ciclo)
                    primeiro, segundo = grupos
                    self.assertEqual(sorted(primeiro + segundo), list(range(n)))
                    for a in grafo:
                        for b in grafo[a]:
                            self.assertNotEqual(a in primeiro, b in primeiro)
                else:
                    self.assertIsNone(grupos)
                    self._verificar_ciclo_impar(grafo, ciclo)
        self.assertEqual(resultados, {True, False})

    def test_nao_altera_o_grafo(self):
        grafo = {1: [2], 2: [3]}
        dividir_em_dois_grupos(grafo)
        self.assertEqual(grafo, {1: [2], 2: [3]})


if __name__ == "__main__":
    unittest.main()
