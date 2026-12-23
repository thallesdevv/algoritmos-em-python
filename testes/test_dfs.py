import unittest

from algoritmos.dfs import dfs, dfs_recursiva


class TestDfs(unittest.TestCase):
    def verificar(self, grafo, origem, esperado):
        for funcao in (dfs, dfs_recursiva):
            with self.subTest(funcao=funcao.__name__):
                self.assertEqual(funcao(grafo, origem), esperado)

    def test_aprofunda_antes_de_voltar(self):
        grafo = {1: [2, 3], 2: [4], 3: [5], 4: [6], 5: [], 6: []}
        self.verificar(grafo, 1, [1, 2, 4, 6, 3, 5])

    def test_vizinho_alcancado_antes_por_outro_caminho(self):
        self.verificar({1: [2, 3], 2: [3], 3: [4], 4: []}, 1, [1, 2, 3, 4])

    def test_um_vertice(self):
        self.verificar({"a": []}, "a", ["a"])

    def test_ciclo_e_laco_nao_repetem_vertices(self):
        self.verificar({1: [1, 2], 2: [3], 3: [1]}, 1, [1, 2, 3])

    def test_arestas_duplicadas(self):
        self.verificar({1: [2, 2], 2: [1, 1]}, 1, [1, 2])

    def test_ignora_componente_desconexo(self):
        self.verificar({1: [2], 2: [1], 3: [4], 4: [3]}, 3, [3, 4])

    def test_vertice_sem_chave_propria(self):
        self.verificar({-1: [-2]}, -1, [-1, -2])
        self.verificar({-1: [-2]}, -2, [-2])

    def test_grafo_vazio_ou_origem_inexistente(self):
        for funcao in (dfs, dfs_recursiva):
            with self.subTest(funcao=funcao.__name__):
                with self.assertRaises(ValueError):
                    funcao({}, 1)
                with self.assertRaises(ValueError):
                    funcao({1: [2]}, 9)

    def test_iterativa_suporta_grafo_profundo(self):
        tamanho = 20_000
        grafo = {i: [i + 1] for i in range(tamanho)}
        self.assertEqual(dfs(grafo, 0), list(range(tamanho + 1)))


if __name__ == "__main__":
    unittest.main()
