import unittest

from algoritmos.tonelli_shanks import (
    eh_primo,
    eh_residuo_quadratico,
    raizes_quadradas_modulares,
)


class TestTonelliShanks(unittest.TestCase):
    def test_exemplos_conhecidos(self):
        self.assertEqual(raizes_quadradas_modulares(10, 13), [6, 7])
        self.assertEqual(raizes_quadradas_modulares(5, 41), [13, 28])

    def test_sem_solucao(self):
        self.assertEqual(raizes_quadradas_modulares(5, 13), [])
        self.assertFalse(eh_residuo_quadratico(5, 13))

    def test_zero_e_multiplos_do_modulo(self):
        self.assertEqual(raizes_quadradas_modulares(0, 7), [0])
        self.assertEqual(raizes_quadradas_modulares(21, 7), [0])

    def test_modulo_dois(self):
        self.assertEqual(raizes_quadradas_modulares(0, 2), [0])
        self.assertEqual(raizes_quadradas_modulares(3, 2), [1])

    def test_negativo_e_maior_que_o_modulo(self):
        self.assertEqual(raizes_quadradas_modulares(-1, 13), [5, 8])
        self.assertEqual(raizes_quadradas_modulares(10 + 13 * 4, 13), [6, 7])

    def test_compara_com_forca_bruta(self):
        for p in (2, 3, 5, 7, 11, 13, 17, 41, 97, 193, 257):
            for n in range(p):
                esperado = [x for x in range(p) if x * x % p == n]
                with self.subTest(n=n, p=p):
                    self.assertEqual(raizes_quadradas_modulares(n, p), esperado)
                    self.assertEqual(eh_residuo_quadratico(n, p), bool(esperado))

    def test_primos_grandes(self):
        # 998244353 - 1 é divisível por 2^23, o que exige muitos passos.
        for p in (998244353, 2**61 - 1):
            for x in (2, 123456, 987654321):
                with self.subTest(x=x, p=p):
                    self.assertEqual(
                        raizes_quadradas_modulares(x * x, p), sorted((x, p - x))
                    )

    def test_modulo_invalido(self):
        for p in (-7, 0, 1, 9, 15, 561):
            with self.subTest(p=p):
                with self.assertRaises(ValueError):
                    raizes_quadradas_modulares(4, p)

    def test_eh_primo(self):
        primos = [n for n in range(-5, 50) if eh_primo(n)]
        self.assertEqual(
            primos, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        )
        self.assertFalse(eh_primo(43 * 47))


if __name__ == "__main__":
    unittest.main()
