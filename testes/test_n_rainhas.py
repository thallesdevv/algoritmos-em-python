import unittest
from itertools import combinations

from algoritmos.n_rainhas import (
    contar_solucoes,
    desenhar_tabuleiro,
    gerar_solucoes,
    resolver_n_rainhas,
)


class TestNRainhas(unittest.TestCase):
    def test_uma_rainha(self):
        self.assertEqual(list(gerar_solucoes(1)), [[0]])

    def test_tamanhos_sem_solucao(self):
        for n in (2, 3):
            with self.subTest(n=n):
                self.assertIsNone(resolver_n_rainhas(n))
                self.assertEqual(contar_solucoes(n), 0)

    def test_quatro_rainhas(self):
        self.assertEqual(list(gerar_solucoes(4)), [[1, 3, 0, 2], [2, 0, 3, 1]])

    def test_quantidades_conhecidas(self):
        for n, esperado in ((5, 10), (6, 4), (7, 40), (8, 92)):
            with self.subTest(n=n):
                self.assertEqual(contar_solucoes(n), esperado)

    def test_nenhuma_rainha_se_ataca(self):
        for solucao in gerar_solucoes(7):
            self.assertEqual(len(solucao), 7)
            for (linha_a, coluna_a), (linha_b, coluna_b) in combinations(
                enumerate(solucao), 2
            ):
                self.assertNotEqual(coluna_a, coluna_b)
                self.assertNotEqual(abs(linha_a - linha_b), abs(coluna_a - coluna_b))

    def test_solucoes_sem_repeticao(self):
        solucoes = [tuple(solucao) for solucao in gerar_solucoes(8)]
        self.assertEqual(len(solucoes), len(set(solucoes)))

    def test_primeira_solucao(self):
        self.assertEqual(resolver_n_rainhas(8), next(gerar_solucoes(8)))

    def test_desenho(self):
        self.assertEqual(desenhar_tabuleiro([1, 0]), ". R\nR .")

    def test_n_invalido(self):
        for n in (0, -1):
            with self.subTest(n=n):
                with self.assertRaises(ValueError):
                    resolver_n_rainhas(n)
                with self.assertRaises(ValueError):
                    contar_solucoes(n)


if __name__ == "__main__":
    unittest.main()
