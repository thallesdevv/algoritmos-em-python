import unittest

from algoritmos.equacao_diofantina import (
    resolver_equacao_diofantina,
    solucoes_nao_negativas,
)


class TestResolverEquacaoDiofantina(unittest.TestCase):
    def test_caso_comum(self):
        self.assertEqual(resolver_equacao_diofantina(3, 5, 1), ((2, -1), (5, -3)))

    def test_sem_solucao(self):
        self.assertIsNone(resolver_equacao_diofantina(6, 9, 20))
        self.assertIsNone(resolver_equacao_diofantina(4, 0, 6))

    def test_coeficiente_zero(self):
        self.assertEqual(resolver_equacao_diofantina(4, 0, -8), ((-2, 0), (0, -1)))
        self.assertEqual(resolver_equacao_diofantina(0, 4, -8), ((0, -2), (1, 0)))

    def test_termo_independente_zero(self):
        self.assertEqual(resolver_equacao_diofantina(4, 6, 0), ((0, 0), (3, -2)))

    def test_ambos_zero(self):
        with self.assertRaises(ValueError):
            resolver_equacao_diofantina(0, 0, 0)

    def test_numeros_grandes(self):
        a, b = 10**40 + 1, 10**39 + 7
        solucao = resolver_equacao_diofantina(a, b, a * 17 - b * 23)
        self.assertIsNotNone(solucao)
        (x, y), _ = solucao
        self.assertEqual(a * x + b * y, a * 17 - b * 23)

    def test_compara_com_forca_bruta(self):
        faixa = range(-12, 13)
        for a in range(-6, 7):
            for b in range(-6, 7):
                if a == 0 and b == 0:
                    continue
                for c in range(-8, 9):
                    with self.subTest(a=a, b=b, c=c):
                        esperado = {
                            (x, y) for x in faixa for y in faixa if a * x + b * y == c
                        }
                        solucao = resolver_equacao_diofantina(a, b, c)
                        if solucao is None:
                            self.assertEqual(esperado, set())
                            continue
                        (x, y), (passo_x, passo_y) = solucao
                        geradas = {
                            (x + t * passo_x, y + t * passo_y) for t in range(-40, 41)
                        }
                        self.assertTrue(
                            all(a * px + b * py == c for px, py in geradas)
                        )
                        self.assertLessEqual(esperado, geradas)


class TestSolucoesNaoNegativas(unittest.TestCase):
    def test_caso_comum(self):
        self.assertEqual(solucoes_nao_negativas(2, 5, 20), [(0, 4), (5, 2), (10, 0)])

    def test_sem_solucoes(self):
        self.assertEqual(solucoes_nao_negativas(3, 5, 7), [])
        self.assertEqual(solucoes_nao_negativas(2, 4, 7), [])
        self.assertEqual(solucoes_nao_negativas(2, 3, -6), [])

    def test_total_zero(self):
        self.assertEqual(solucoes_nao_negativas(2, 3, 0), [(0, 0)])

    def test_compara_com_forca_bruta(self):
        for a in range(1, 7):
            for b in range(1, 7):
                for c in range(31):
                    esperado = [
                        (x, y)
                        for x in range(c + 1)
                        for y in range(c + 1)
                        if a * x + b * y == c
                    ]
                    self.assertEqual(solucoes_nao_negativas(a, b, c), esperado)

    def test_coeficientes_invalidos(self):
        for a, b in [(0, 3), (3, 0), (-2, 5), (2, -5)]:
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                solucoes_nao_negativas(a, b, 10)


if __name__ == "__main__":
    unittest.main()
