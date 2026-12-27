import random
import unittest

from algoritmos.eliminacao_gaussiana import eliminacao_gaussiana


class TestEliminacaoGaussiana(unittest.TestCase):
    def assert_solucao(self, obtida, esperada):
        self.assertEqual(len(obtida), len(esperada))
        for valor, correto in zip(obtida, esperada):
            self.assertAlmostEqual(valor, correto, places=8)

    def test_sistema_3x3_com_negativos(self):
        matriz = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
        self.assert_solucao(eliminacao_gaussiana(matriz, [8, -11, -3]), [2, 3, -1])

    def test_uma_equacao(self):
        self.assert_solucao(eliminacao_gaussiana([[4]], [-10]), [-2.5])

    def test_pivo_zero_exige_troca_de_linhas(self):
        matriz = [[0, 2, 1], [1, 0, 0], [3, 0, 1]]
        self.assert_solucao(eliminacao_gaussiana(matriz, [7, 1, 6]), [1, 2, 3])

    def test_pivo_minusculo_nao_perde_precisao(self):
        self.assert_solucao(eliminacao_gaussiana([[1e-20, 1], [1, 1]], [1, 2]), [1, 1])

    def test_linhas_com_escalas_muito_diferentes(self):
        matriz = [[1e-15, 2e-15], [3e10, -1e10]]
        self.assert_solucao(eliminacao_gaussiana(matriz, [5e-15, 1e10]), [1, 2])

    def test_termos_nulos(self):
        self.assert_solucao(eliminacao_gaussiana([[1, 2], [3, 4]], [0, 0]), [0, 0])

    def test_sistemas_aleatorios(self):
        gerador = random.Random(42)
        for n in range(1, 9):
            esperada = [gerador.uniform(-10, 10) for _ in range(n)]
            matriz = [[gerador.uniform(-5, 5) for _ in range(n)] for _ in range(n)]
            for i in range(n):
                matriz[i][i] += 10 * n  # diagonal dominante: nunca é singular
            termos = [sum(a * x for a, x in zip(linha, esperada)) for linha in matriz]
            with self.subTest(n=n):
                self.assert_solucao(eliminacao_gaussiana(matriz, termos), esperada)

    def test_nao_modifica_as_entradas(self):
        matriz, termos = [[0, 1], [2, 3]], [4, 5]
        eliminacao_gaussiana(matriz, termos)
        self.assertEqual(matriz, [[0, 1], [2, 3]])
        self.assertEqual(termos, [4, 5])

    def test_matriz_singular(self):
        casos = [
            ([[1, 2], [1, 2]], [3, 3]),  # linhas duplicadas: infinitas soluções
            ([[1, 2], [2, 4]], [3, 7]),  # equações incompatíveis
            ([[0, 0], [1, 1]], [0, 1]),  # linha nula
            ([[0.1, 0.2, 0.3], [0.4, 0.5, 0.6], [0.7, 0.8, 0.9]], [1, 2, 3]),
        ]
        for matriz, termos in casos:
            with self.subTest(matriz=matriz), self.assertRaises(ValueError):
                eliminacao_gaussiana(matriz, termos)

    def test_entradas_invalidas(self):
        casos = [
            ([], []),
            ([[1, 2]], [1]),
            ([[1, 2], [3]], [1, 2]),
            ([[1, 2], [3, 4]], [1]),
            ([[float("nan")]], [1]),
            ([[1]], [float("inf")]),
        ]
        for matriz, termos in casos:
            with self.subTest(matriz=matriz), self.assertRaises(ValueError):
                eliminacao_gaussiana(matriz, termos)


if __name__ == "__main__":
    unittest.main()
