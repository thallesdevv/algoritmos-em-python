import unittest

from algoritmos.mdc_euclides import mdc, mdc_estendido


class TestMdc(unittest.TestCase):
    def test_casos_comuns(self):
        self.assertEqual(mdc(48, 18), 6)
        self.assertEqual(mdc(18, 48), 6)
        self.assertEqual(mdc(100, 75), 25)

    def test_coprimos(self):
        self.assertEqual(mdc(17, 5), 1)
        self.assertEqual(mdc(35, 64), 1)

    def test_numeros_iguais(self):
        self.assertEqual(mdc(9, 9), 9)

    def test_com_zero(self):
        self.assertEqual(mdc(0, 7), 7)
        self.assertEqual(mdc(7, 0), 7)
        self.assertEqual(mdc(0, 0), 0)

    def test_negativos(self):
        self.assertEqual(mdc(-12, 8), 4)
        self.assertEqual(mdc(12, -8), 4)
        self.assertEqual(mdc(-12, -8), 4)

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            mdc(4.0, 2)
        with self.assertRaises(ValueError):
            mdc(4, "2")
        with self.assertRaises(ValueError):
            mdc(True, 2)


class TestMdcEstendido(unittest.TestCase):
    def test_identidade_de_bezout(self):
        pares = [(240, 46), (3, 7), (-12, 8), (12, -8), (-5, -15), (0, 9), (9, 0)]
        for a, b in pares:
            with self.subTest(a=a, b=b):
                d, x, y = mdc_estendido(a, b)
                self.assertEqual(d, mdc(a, b))
                self.assertEqual(a * x + b * y, d)

    def test_zero_zero(self):
        d, x, y = mdc_estendido(0, 0)
        self.assertEqual(d, 0)

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            mdc_estendido(1.5, 2)


if __name__ == "__main__":
    unittest.main()
