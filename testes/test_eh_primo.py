import unittest

from algoritmos.eh_primo import eh_primo


class TestEhPrimo(unittest.TestCase):
    def test_primos_ate_cinquenta(self):
        esperados = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        self.assertEqual([n for n in range(51) if eh_primo(n)], esperados)

    def test_zero_e_um(self):
        self.assertFalse(eh_primo(0))
        self.assertFalse(eh_primo(1))

    def test_negativos(self):
        self.assertFalse(eh_primo(-1))
        self.assertFalse(eh_primo(-7))

    def test_quadrados_de_primos(self):
        for primo in (2, 3, 5, 7, 11, 13, 97):
            with self.subTest(primo=primo):
                self.assertFalse(eh_primo(primo * primo))

    def test_numeros_de_carmichael(self):
        for numero in (561, 1105, 1729, 2465):
            with self.subTest(numero=numero):
                self.assertFalse(eh_primo(numero))

    def test_numeros_grandes(self):
        self.assertTrue(eh_primo(2_147_483_647))
        self.assertFalse(eh_primo(99_991 * 99_989))

    def test_entradas_invalidas(self):
        for valor in (7.0, "7", None, True):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    eh_primo(valor)


if __name__ == "__main__":
    unittest.main()
