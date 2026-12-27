import random
import unittest

from algoritmos.metodo_de_jacobi import eh_diagonal_dominante, metodo_de_jacobi


class TestMetodoDeJacobi(unittest.TestCase):
    def assert_solucao(self, obtida, esperada):
        self.assertEqual(len(obtida), len(esperada))
        for valor, correto in zip(obtida, esperada):
            self.assertAlmostEqual(valor, correto, places=7)

    def test_sistema_3x3_com_negativos(self):
        matriz = [[10, -1, 2], [1, -8, 3], [2, 1, 7]]
        self.assert_solucao(metodo_de_jacobi(matriz, [21, 23, -6]), [2, -3, -1])

    def test_uma_equacao(self):
        self.assert_solucao(metodo_de_jacobi([[4]], [-10]), [-2.5])

    def test_termos_nulos(self):
        self.assertEqual(metodo_de_jacobi([[3, 1], [1, 3]], [0, 0]), [0, 0])

    def test_uma_iteracao_a_partir_da_solucao(self):
        obtida = metodo_de_jacobi(
            [[4, 1], [2, 5]], [6, 12], inicial=[1, 2], max_iteracoes=1
        )
        self.assertEqual(obtida, [1, 2])

    def test_palpite_distante_converge(self):
        obtida = metodo_de_jacobi([[4, 1], [2, 5]], [6, 12], inicial=[1e6, -1e6])
        self.assert_solucao(obtida, [1, 2])

    def test_converge_sem_diagonal_dominante(self):
        # O raio espectral da iteração é sqrt(0,5) < 1, apesar da primeira linha.
        matriz = [[1, 2], [0.25, 1]]
        self.assertFalse(eh_diagonal_dominante(matriz))
        self.assert_solucao(metodo_de_jacobi(matriz, [5, 2.25]), [1, 2])

    def test_sistemas_aleatorios(self):
        gerador = random.Random(42)
        for n in range(1, 9):
            esperada = [gerador.uniform(-10, 10) for _ in range(n)]
            matriz = [[gerador.uniform(-5, 5) for _ in range(n)] for _ in range(n)]
            for i in range(n):
                matriz[i][i] = 10 * n
            termos = [sum(a * x for a, x in zip(linha, esperada)) for linha in matriz]
            with self.subTest(n=n):
                self.assertTrue(eh_diagonal_dominante(matriz))
                self.assert_solucao(metodo_de_jacobi(matriz, termos), esperada)

    def test_nao_modifica_as_entradas(self):
        matriz, termos, inicial = [[4, 1], [2, 5]], [6, 12], [0, 0]
        metodo_de_jacobi(matriz, termos, inicial)
        self.assertEqual(matriz, [[4, 1], [2, 5]])
        self.assertEqual(termos, [6, 12])
        self.assertEqual(inicial, [0, 0])

    def test_nao_converge(self):
        casos = [
            ([[1, 2], [3, 1]], [3, 4]),  # diverge
            ([[1, 1], [1, 1]], [2, 2]),  # singular: oscila entre dois vetores
        ]
        for matriz, termos in casos:
            with self.subTest(matriz=matriz):
                with self.assertRaisesRegex(ValueError, "não convergiu"):
                    metodo_de_jacobi(matriz, termos)

    def test_limite_de_iteracoes(self):
        with self.assertRaisesRegex(ValueError, "não convergiu"):
            metodo_de_jacobi([[4, 1], [2, 5]], [6, 12], max_iteracoes=2)

    def test_sistemas_invalidos(self):
        casos = [
            ([], []),
            ([[1, 2]], [1]),
            ([[1, 2], [3]], [1, 2]),
            ([[3, 1], [1, 3]], [1]),
            ([[0, 1], [1, 0]], [1, 2]),
            ([[float("nan")]], [1]),
            ([[1]], [float("inf")]),
        ]
        for matriz, termos in casos:
            with self.subTest(matriz=matriz), self.assertRaises(ValueError):
                metodo_de_jacobi(matriz, termos)

    def test_parametros_invalidos(self):
        casos = [
            {"inicial": []},
            {"inicial": [1, 2]},
            {"inicial": [float("nan")]},
            {"tolerancia": 0},
            {"tolerancia": -1e-6},
            {"tolerancia": float("nan")},
            {"max_iteracoes": 0},
        ]
        for parametros in casos:
            with self.subTest(parametros=parametros), self.assertRaises(ValueError):
                metodo_de_jacobi([[2]], [4], **parametros)


class TestEhDiagonalDominante(unittest.TestCase):
    def test_dominancia_deve_ser_estrita(self):
        self.assertTrue(eh_diagonal_dominante([[-3, 2], [1, 2]]))
        self.assertFalse(eh_diagonal_dominante([[2, 2], [1, 2]]))

    def test_matriz_nao_quadrada(self):
        with self.assertRaises(ValueError):
            eh_diagonal_dominante([[1, 2, 3], [4, 5, 6]])


if __name__ == "__main__":
    unittest.main()
