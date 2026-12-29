import math
import unittest

from algoritmos.eh_primo import eh_primo
from algoritmos.fatoracao_em_primos import fatorar, fatorar_com_expoentes


class TestFatoracaoEmPrimos(unittest.TestCase):
    def test_numero_composto(self):
        self.assertEqual(fatorar(84), [2, 2, 3, 7])

    def test_um_nao_tem_fatores(self):
        self.assertEqual(fatorar(1), [])
        self.assertEqual(fatorar_com_expoentes(1), {})

    def test_primos(self):
        for primo in (2, 3, 5, 7, 25_013, 1_000_003):
            with self.subTest(primo=primo):
                self.assertEqual(fatorar(primo), [primo])

    def test_potencias_de_primo(self):
        self.assertEqual(fatorar(1024), [2] * 10)
        self.assertEqual(fatorar(49), [7, 7])
        self.assertEqual(fatorar(25), [5, 5])

    def test_produto_de_primos_grandes(self):
        self.assertEqual(fatorar(10_007 * 10_009), [10_007, 10_009])

    def test_expoentes(self):
        self.assertEqual(fatorar_com_expoentes(2**4 * 3 * 11**2), {2: 4, 3: 1, 11: 2})

    def test_fatores_sao_primos_ordenados_e_reconstroem_o_numero(self):
        for numero in range(1, 2001):
            with self.subTest(numero=numero):
                fatores = fatorar(numero)
                self.assertEqual(math.prod(fatores), numero)
                self.assertEqual(fatores, sorted(fatores))
                self.assertTrue(all(eh_primo(fator) for fator in fatores))

    def test_zero_e_negativos(self):
        for invalido in (0, -1, -12):
            with self.subTest(invalido=invalido):
                with self.assertRaises(ValueError):
                    fatorar(invalido)
                with self.assertRaises(ValueError):
                    fatorar_com_expoentes(invalido)

    def test_tipos_invalidos(self):
        for invalido in (12.0, "12", None, True):
            with self.subTest(invalido=invalido):
                with self.assertRaises(ValueError):
                    fatorar(invalido)


if __name__ == "__main__":
    unittest.main()
