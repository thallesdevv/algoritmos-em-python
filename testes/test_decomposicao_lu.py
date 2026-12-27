import random
import unittest

from algoritmos.decomposicao_lu import (
    decomposicao_lu,
    determinante_com_lu,
    resolver_com_lu,
)


class TestDecomposicaoLU(unittest.TestCase):
    def verificar_fatoracao(self, matriz):
        """Confere o formato dos fatores e a igualdade P·A = L·U."""
        inferior, superior, permutacao, _ = decomposicao_lu(matriz)
        n = len(matriz)
        self.assertEqual(set(permutacao), set(range(n)))
        for i in range(n):
            self.assertEqual(inferior[i][i], 1.0)
            for j in range(n):
                if j > i:
                    self.assertEqual(inferior[i][j], 0.0)
                if j < i:
                    self.assertEqual(superior[i][j], 0.0)
                produto = sum(inferior[i][k] * superior[k][j] for k in range(n))
                self.assertAlmostEqual(produto, matriz[permutacao[i]][j])

    def test_matriz_3x3(self):
        self.verificar_fatoracao([[2, -1, -2], [-4, 6, 3], [-4, -2, 8]])

    def test_um_elemento(self):
        fatoracao = decomposicao_lu([[-5]])
        self.assertEqual(fatoracao, ([[1.0]], [[-5.0]], [0], 1))
        self.assertEqual(resolver_com_lu(fatoracao, [10]), [-2.0])

    def test_pivo_zero_exige_troca(self):
        matriz = [[0, 1], [1, 0]]
        self.verificar_fatoracao(matriz)
        fatoracao = decomposicao_lu(matriz)
        self.assertEqual(resolver_com_lu(fatoracao, [5, 7]), [7.0, 5.0])
        self.assertEqual(determinante_com_lu(fatoracao), -1.0)

    def test_matrizes_aleatorias(self):
        gerador = random.Random(42)
        for n in range(1, 9):
            matriz = [[gerador.uniform(-10, 10) for _ in range(n)] for _ in range(n)]
            self.verificar_fatoracao(matriz)
            esperado = [gerador.uniform(-10, 10) for _ in range(n)]
            termos = [sum(a * x for a, x in zip(linha, esperado)) for linha in matriz]
            solucao = resolver_com_lu(decomposicao_lu(matriz), termos)
            for obtido, valor in zip(solucao, esperado):
                self.assertAlmostEqual(obtido, valor, places=6)

    def test_reaproveita_fatoracao(self):
        # Resolver para cada coluna da identidade produz a inversa.
        fatoracao = decomposicao_lu([[4, 7], [2, 6]])
        for termos, esperado in (([1, 0], [0.6, -0.2]), ([0, 1], [-0.7, 0.4])):
            for obtido, valor in zip(resolver_com_lu(fatoracao, termos), esperado):
                self.assertAlmostEqual(obtido, valor)

    def test_determinante(self):
        fatoracao = decomposicao_lu([[6, 1, 1], [4, -2, 5], [2, 8, 7]])
        self.assertAlmostEqual(determinante_com_lu(fatoracao), -306)

    def test_matriz_singular(self):
        for matriz in (
            [[0, 0], [0, 0]],
            [[1, 2], [2, 4]],
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            [[0.1, 0.2, 0.3], [0.4, 0.5, 0.6], [0.7, 0.8, 0.9]],
        ):
            with self.subTest(matriz=matriz):
                self.verificar_fatoracao(matriz)
                fatoracao = decomposicao_lu(matriz)
                self.assertAlmostEqual(determinante_com_lu(fatoracao), 0)
                with self.assertRaises(ValueError):
                    resolver_com_lu(fatoracao, [1] * len(matriz))

    def test_escalas_diferentes_nao_sao_singulares(self):
        fatoracao = decomposicao_lu([[1e-20, 0], [0, 1e10]])
        solucao = resolver_com_lu(fatoracao, [2e-20, 3e10])
        self.assertAlmostEqual(solucao[0], 2)
        self.assertAlmostEqual(solucao[1], 3)

    def test_nao_modifica_entrada(self):
        matriz = [[1, 2], [3, 4]]
        decomposicao_lu(matriz)
        self.assertEqual(matriz, [[1, 2], [3, 4]])

    def test_matriz_invalida(self):
        for matriz in ([], [[]], [[1, 2]], [[1, 2], [3]], [[float("nan")]]):
            with self.subTest(matriz=matriz):
                with self.assertRaises(ValueError):
                    decomposicao_lu(matriz)

    def test_termos_invalidos(self):
        fatoracao = decomposicao_lu([[1, 0], [0, 1]])
        for termos in ([], [1], [1, 2, 3], [1, float("inf")]):
            with self.subTest(termos=termos):
                with self.assertRaises(ValueError):
                    resolver_com_lu(fatoracao, termos)


if __name__ == "__main__":
    unittest.main()
