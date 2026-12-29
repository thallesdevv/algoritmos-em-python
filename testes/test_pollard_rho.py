import unittest

from algoritmos.fatoracao_em_primos import fatorar
from algoritmos.pollard_rho import encontrar_divisor, fatorar_pollard_rho


class TestPollardRho(unittest.TestCase):
    def test_numero_composto(self):
        self.assertEqual(fatorar_pollard_rho(84), [2, 2, 3, 7])

    def test_um_nao_tem_fatores(self):
        self.assertEqual(fatorar_pollard_rho(1), [])

    def test_primos(self):
        for primo in (2, 3, 41, 43, 1_000_003, 2**61 - 1):
            with self.subTest(primo=primo):
                self.assertEqual(fatorar_pollard_rho(primo), [primo])

    def test_potencias_de_primo(self):
        self.assertEqual(fatorar_pollard_rho(2**20), [2] * 20)
        self.assertEqual(fatorar_pollard_rho(43**2), [43, 43])
        self.assertEqual(fatorar_pollard_rho(10_007**3), [10_007] * 3)

    def test_produto_de_primos_grandes(self):
        p, q = 1_000_000_007, 1_000_000_009
        self.assertEqual(fatorar_pollard_rho(p * q), [p, q])
        self.assertEqual(fatorar_pollard_rho(6 * p * q), [2, 3, p, q])

    def test_numeros_de_carmichael(self):
        self.assertEqual(fatorar_pollard_rho(561), [3, 11, 17])
        self.assertEqual(fatorar_pollard_rho(294_409), [37, 73, 109])
        self.assertEqual(fatorar_pollard_rho(118_901_521), [271, 541, 811])

    def test_pseudoprimo_forte(self):
        # Composto que engana Miller-Rabin nas bases 2, 3, 5 e 7.
        self.assertEqual(
            fatorar_pollard_rho(3_215_031_751), [151, 751, 28_351]
        )

    def test_mesmo_resultado_da_divisao_por_tentativa(self):
        for numero in range(1, 5001):
            with self.subTest(numero=numero):
                self.assertEqual(fatorar_pollard_rho(numero), fatorar(numero))

    def test_divisor_e_proprio(self):
        for numero in (4, 9, 25, 1849, 8051, 10_007 * 10_009):
            with self.subTest(numero=numero):
                divisor = encontrar_divisor(numero)
                self.assertTrue(1 < divisor < numero)
                self.assertEqual(numero % divisor, 0)

    def test_primo_nao_tem_divisor_proprio(self):
        for primo in (2, 43, 1_000_003):
            with self.subTest(primo=primo):
                with self.assertRaises(ValueError):
                    encontrar_divisor(primo)

    def test_valores_fora_do_dominio(self):
        for invalido in (0, -1, -12):
            with self.subTest(invalido=invalido):
                with self.assertRaises(ValueError):
                    fatorar_pollard_rho(invalido)
        for invalido in (1, 0, -15):
            with self.subTest(invalido=invalido):
                with self.assertRaises(ValueError):
                    encontrar_divisor(invalido)

    def test_tipos_invalidos(self):
        for invalido in (12.0, "12", None, True):
            with self.subTest(invalido=invalido):
                with self.assertRaises(ValueError):
                    fatorar_pollard_rho(invalido)
                with self.assertRaises(ValueError):
                    encontrar_divisor(invalido)


if __name__ == "__main__":
    unittest.main()
