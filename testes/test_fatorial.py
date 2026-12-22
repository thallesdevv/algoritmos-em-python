import math
import unittest

from algoritmos.fatorial import fatorial_iterativo, fatorial_recursivo

VERSOES = (fatorial_iterativo, fatorial_recursivo)


class TestFatorial(unittest.TestCase):
    def test_zero_e_um(self):
        for fatorial in VERSOES:
            with self.subTest(versao=fatorial.__name__):
                self.assertEqual(fatorial(0), 1)
                self.assertEqual(fatorial(1), 1)

    def test_valores_conhecidos(self):
        casos = {2: 2, 3: 6, 4: 24, 5: 120, 10: 3628800}
        for fatorial in VERSOES:
            for n, esperado in casos.items():
                with self.subTest(versao=fatorial.__name__, n=n):
                    self.assertEqual(fatorial(n), esperado)

    def test_confere_com_a_biblioteca_padrao(self):
        for fatorial in VERSOES:
            for n in range(60):
                with self.subTest(versao=fatorial.__name__, n=n):
                    self.assertEqual(fatorial(n), math.factorial(n))

    def test_negativo_levanta_erro(self):
        for fatorial in VERSOES:
            for n in (-1, -10):
                with self.subTest(versao=fatorial.__name__, n=n):
                    with self.assertRaises(ValueError):
                        fatorial(n)

    def test_iterativo_passa_do_limite_de_recursao(self):
        self.assertEqual(fatorial_iterativo(3000), math.factorial(3000))


if __name__ == "__main__":
    unittest.main()
