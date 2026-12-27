import random
import unittest
from math import hypot, sqrt

from algoritmos.metodo_da_potencia import metodo_da_potencia


class TestMetodoDaPotencia(unittest.TestCase):
    def assert_autopar(self, matriz, autovalor, autovetor):
        """Confere se o autovetor é unitário e satisfaz A·v = λ·v."""
        self.assertAlmostEqual(hypot(*autovetor), 1)
        for linha, componente in zip(matriz, autovetor):
            produto = sum(a * v for a, v in zip(linha, autovetor))
            self.assertAlmostEqual(produto, autovalor * componente, places=7)

    def test_autovalores_conhecidos(self):
        casos = [
            ([[2, 1], [1, 2]], 3),
            ([[4, 1], [2, 3]], 5),  # não simétrica
            ([[1, 1], [1, 0]], (1 + sqrt(5)) / 2),  # Fibonacci: razão áurea
            ([[2, -1, 0], [-1, 2, -1], [0, -1, 2]], 2 + sqrt(2)),
        ]
        for matriz, esperado in casos:
            with self.subTest(matriz=matriz):
                autovalor, autovetor = metodo_da_potencia(matriz)
                self.assertAlmostEqual(autovalor, esperado)
                self.assert_autopar(matriz, autovalor, autovetor)

    def test_autovalor_dominante_negativo(self):
        matriz = [[-5, 0], [0, 3]]
        autovalor, autovetor = metodo_da_potencia(matriz)
        self.assertAlmostEqual(autovalor, -5)
        self.assert_autopar(matriz, autovalor, autovetor)

    def test_matriz_1x1(self):
        autovalor, autovetor = metodo_da_potencia([[-7]])
        self.assertAlmostEqual(autovalor, -7)
        self.assertAlmostEqual(abs(autovetor[0]), 1)

    def test_autovalor_dominante_repetido(self):
        matriz = [[2, 0, 0], [0, 2, 0], [0, 0, 1]]
        autovalor, autovetor = metodo_da_potencia(matriz)
        self.assertAlmostEqual(autovalor, 2)
        self.assert_autopar(matriz, autovalor, autovetor)

    def test_autovalor_zero(self):
        for matriz in ([[0, 0], [0, 0]], [[0, 1], [0, 0]]):
            with self.subTest(matriz=matriz):
                autovalor, autovetor = metodo_da_potencia(matriz)
                self.assertEqual(autovalor, 0)
                self.assert_autopar(matriz, autovalor, autovetor)

    def test_escalas_extremas(self):
        for escala in (1e-100, 1e100):
            with self.subTest(escala=escala):
                matriz = [[2 * escala, escala], [escala, 2 * escala]]
                autovalor, _ = metodo_da_potencia(matriz)
                self.assertAlmostEqual(autovalor / escala, 3)

    def test_palpite_sem_componente_dominante(self):
        # [1, 1] é autovetor de 1 e ortogonal ao autovetor dominante, [1, -1].
        matriz = [[2, -1], [-1, 2]]
        self.assertAlmostEqual(metodo_da_potencia(matriz, inicial=[1, 1])[0], 1)
        self.assertAlmostEqual(metodo_da_potencia(matriz, inicial=[1, 0])[0], 3)

    def test_matrizes_aleatorias_com_autovalor_conhecido(self):
        # I - 2·u·uᵀ é ortogonal e simétrica, então H·D·H tem os autovalores de D.
        gerador = random.Random(42)
        for n in range(2, 8):
            u = [gerador.uniform(-1, 1) for _ in range(n)]
            norma = hypot(*u)
            u = [valor / norma for valor in u]
            h = [[(i == j) - 2 * u[i] * u[j] for j in range(n)] for i in range(n)]
            d = [-10] + [gerador.uniform(-6, 6) for _ in range(n - 1)]
            matriz = [
                [sum(h[i][k] * d[k] * h[k][j] for k in range(n)) for j in range(n)]
                for i in range(n)
            ]
            with self.subTest(n=n):
                autovalor, autovetor = metodo_da_potencia(matriz)
                self.assertAlmostEqual(autovalor, -10)
                self.assert_autopar(matriz, autovalor, autovetor)

    def test_nao_modifica_as_entradas(self):
        matriz, inicial = [[2, 1], [1, 2]], [1, 0]
        metodo_da_potencia(matriz, inicial)
        self.assertEqual(matriz, [[2, 1], [1, 2]])
        self.assertEqual(inicial, [1, 0])

    def test_nao_converge(self):
        casos = [
            [[3, 0], [0, -3]],  # módulos iguais e sinais opostos
            [[0, -1], [1, 0]],  # rotação: autovalores complexos
        ]
        for matriz in casos:
            with self.subTest(matriz=matriz):
                with self.assertRaisesRegex(ValueError, "não convergiu"):
                    metodo_da_potencia(matriz)

    def test_limite_de_iteracoes(self):
        with self.assertRaisesRegex(ValueError, "não convergiu"):
            metodo_da_potencia([[4, 1], [2, 3]], max_iteracoes=2)

    def test_matrizes_invalidas(self):
        casos = [
            [],
            [[]],
            [[1, 2]],
            [[1, 2], [3]],
            [[float("nan")]],
            [[float("inf")]],
            [[1e308, 1e308], [1e308, 1e308]],  # o produto estoura
        ]
        for matriz in casos:
            with self.subTest(matriz=matriz), self.assertRaises(ValueError):
                metodo_da_potencia(matriz)

    def test_parametros_invalidos(self):
        casos = [
            {"inicial": []},
            {"inicial": [1]},
            {"inicial": [0, 0]},
            {"inicial": [1, float("nan")]},
            {"tolerancia": 0},
            {"tolerancia": -1e-6},
            {"tolerancia": float("nan")},
            {"max_iteracoes": 0},
        ]
        for parametros in casos:
            with self.subTest(parametros=parametros), self.assertRaises(ValueError):
                metodo_da_potencia([[2, 1], [1, 2]], **parametros)


if __name__ == "__main__":
    unittest.main()
