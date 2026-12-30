import random
import unittest
from itertools import combinations

from algoritmos.soma_de_subconjuntos import (
    soma_de_subconjuntos,
    todos_os_subconjuntos_com_soma,
)


class TestSomaDeSubconjuntos(unittest.TestCase):
    def test_encontra_subconjunto(self):
        self.assertEqual(soma_de_subconjuntos([3, 34, 4, 12, 5, 2], 9), [3, 4, 2])

    def test_sem_solucao(self):
        self.assertIsNone(soma_de_subconjuntos([3, 34, 4, 12, 5, 2], 30))
        self.assertIsNone(soma_de_subconjuntos([1, 2], 4))

    def test_lista_vazia(self):
        self.assertEqual(soma_de_subconjuntos([], 0), [])
        self.assertIsNone(soma_de_subconjuntos([], 1))

    def test_um_elemento(self):
        self.assertEqual(soma_de_subconjuntos([5], 5), [5])
        self.assertIsNone(soma_de_subconjuntos([5], 3))

    def test_nao_reutiliza_elemento(self):
        self.assertIsNone(soma_de_subconjuntos([4], 8))
        self.assertEqual(soma_de_subconjuntos([4, 4], 8), [4, 4])

    def test_negativos(self):
        self.assertEqual(soma_de_subconjuntos([7, -3, 2], -1), [-3, 2])

    def test_entrada_grande(self):
        self.assertIsNone(soma_de_subconjuntos([2] * 2000, 1999))
        self.assertEqual(soma_de_subconjuntos([2] * 2000, 4000), [2] * 2000)

    def test_entradas_invalidas(self):
        for numeros, alvo in (([1.5], 1), (["1"], 1), ([1], 1.0), ([True], 1)):
            with self.subTest(numeros=numeros, alvo=alvo):
                with self.assertRaises(ValueError):
                    soma_de_subconjuntos(numeros, alvo)
                with self.assertRaises(ValueError):
                    todos_os_subconjuntos_com_soma(numeros, alvo)

    def test_nao_altera_a_entrada(self):
        numeros = [5, 1, 3]
        soma_de_subconjuntos(numeros, 4)
        todos_os_subconjuntos_com_soma(numeros, 4)
        self.assertEqual(numeros, [5, 1, 3])


class TestTodosOsSubconjuntosComSoma(unittest.TestCase):
    def test_lista_todos(self):
        self.assertEqual(
            todos_os_subconjuntos_com_soma([5, 4, 3, 2, 1], 5),
            [[1, 4], [2, 3], [5]],
        )

    def test_duplicados_nao_repetem_solucao(self):
        self.assertEqual(todos_os_subconjuntos_com_soma([2, 2, 2], 4), [[2, 2]])

    def test_vazia_e_alvo_zero(self):
        self.assertEqual(todos_os_subconjuntos_com_soma([], 0), [[]])
        self.assertEqual(todos_os_subconjuntos_com_soma([], 3), [])
        self.assertCountEqual(
            todos_os_subconjuntos_com_soma([-1, 0, 1], 0),
            [[], [0], [-1, 1], [-1, 0, 1]],
        )

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(200):
            numeros = [gerador.randint(-6, 6) for _ in range(gerador.randint(0, 8))]
            alvo = gerador.randint(-12, 12)
            esperados = {
                combinacao
                for tamanho in range(len(numeros) + 1)
                for combinacao in combinations(sorted(numeros), tamanho)
                if sum(combinacao) == alvo
            }
            with self.subTest(numeros=numeros, alvo=alvo):
                todos = todos_os_subconjuntos_com_soma(numeros, alvo)
                self.assertCountEqual([tuple(s) for s in todos], esperados)
                um = soma_de_subconjuntos(numeros, alvo)
                if esperados:
                    self.assertIn(tuple(sorted(um)), esperados)
                else:
                    self.assertIsNone(um)


if __name__ == "__main__":
    unittest.main()
