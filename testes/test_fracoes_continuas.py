import unittest
from fractions import Fraction
from math import isqrt

from algoritmos.fracoes_continuas import (
    convergentes,
    fracao_continua,
    fracao_continua_da_raiz,
)


class TestFracaoContinua(unittest.TestCase):
    def test_racional_comum(self):
        self.assertEqual(fracao_continua(415, 93), [4, 2, 6, 7])

    def test_inteiro_e_zero(self):
        self.assertEqual(fracao_continua(5, 1), [5])
        self.assertEqual(fracao_continua(0, 8), [0])

    def test_menor_que_um(self):
        self.assertEqual(fracao_continua(3, 7), [0, 2, 3])

    def test_fracao_nao_simplificada(self):
        self.assertEqual(fracao_continua(830, 186), fracao_continua(415, 93))

    def test_sinais(self):
        self.assertEqual(fracao_continua(-7, 3), [-3, 1, 2])
        self.assertEqual(fracao_continua(7, -3), [-3, 1, 2])
        self.assertEqual(fracao_continua(-7, -3), fracao_continua(7, 3))

    def test_denominador_zero(self):
        with self.assertRaises(ValueError):
            fracao_continua(1, 0)


class TestConvergentes(unittest.TestCase):
    def test_aproximacoes_de_pi(self):
        self.assertEqual(
            convergentes([3, 7, 15, 1]), [(3, 1), (22, 7), (333, 106), (355, 113)]
        )

    def test_um_termo(self):
        self.assertEqual(convergentes([-2]), [(-2, 1)])

    def test_ida_e_volta(self):
        for p in range(-30, 31):
            for q in range(1, 31):
                fracao = Fraction(p, q)
                self.assertEqual(
                    convergentes(fracao_continua(p, q))[-1],
                    (fracao.numerator, fracao.denominator),
                )

    def test_entradas_invalidas(self):
        for termos in ([], [1, 0], [1, 2, -3]):
            with self.subTest(termos=termos), self.assertRaises(ValueError):
                convergentes(termos)


class TestFracaoContinuaDaRaiz(unittest.TestCase):
    def test_periodos_conhecidos(self):
        self.assertEqual(fracao_continua_da_raiz(2), (1, [2]))
        self.assertEqual(fracao_continua_da_raiz(7), (2, [1, 1, 1, 4]))
        self.assertEqual(fracao_continua_da_raiz(23), (4, [1, 3, 1, 8]))

    def test_quadrados_perfeitos(self):
        for raiz in (0, 1, 3, 10):
            self.assertEqual(fracao_continua_da_raiz(raiz * raiz), (raiz, []))

    def test_convergente_resolve_equacao_de_pell(self):
        # O convergente logo antes do fim do período satisfaz p² - n*q² = ±1.
        for n in range(2, 200):
            if isqrt(n) ** 2 == n:
                continue
            inteira, periodo = fracao_continua_da_raiz(n)
            p, q = convergentes([inteira, *periodo[:-1]])[-1]
            self.assertEqual(p * p - n * q * q, (-1) ** len(periodo))

    def test_negativo(self):
        with self.assertRaises(ValueError):
            fracao_continua_da_raiz(-1)


if __name__ == "__main__":
    unittest.main()
