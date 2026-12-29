import unittest
from math import gcd

from algoritmos.totiente_de_euler import totiente, totientes_ate


class TestTotiente(unittest.TestCase):
    def test_um(self):
        self.assertEqual(totiente(1), 1)

    def test_primos(self):
        for primo in (2, 3, 5, 97, 7919):
            self.assertEqual(totiente(primo), primo - 1)

    def test_potencias_de_primo(self):
        self.assertEqual(totiente(2**10), 2**9)
        self.assertEqual(totiente(3**4), 3**4 - 3**3)

    def test_compara_com_a_definicao(self):
        for n in range(1, 201):
            esperado = sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)
            self.assertEqual(totiente(n), esperado)

    def test_multiplicativa_para_coprimos(self):
        self.assertEqual(totiente(35 * 72), totiente(35) * totiente(72))

    def test_teorema_de_euler(self):
        for n in (10, 21, 100):
            for base in range(1, n):
                if gcd(base, n) == 1:
                    self.assertEqual(pow(base, totiente(n), n), 1)

    def test_numero_grande(self):
        self.assertEqual(totiente(1_000_003 * 999_983), 1_000_002 * 999_982)

    def test_entrada_invalida(self):
        for n in (0, -1, -10):
            with self.assertRaises(ValueError):
                totiente(n)


class TestTotientesAte(unittest.TestCase):
    def test_limites_pequenos(self):
        self.assertEqual(totientes_ate(0), [0])
        self.assertEqual(totientes_ate(1), [0, 1])

    def test_igual_ao_calculo_individual(self):
        valores = totientes_ate(500)
        self.assertEqual(len(valores), 501)
        for n in range(1, 501):
            self.assertEqual(valores[n], totiente(n))

    def test_soma_sobre_os_divisores(self):
        valores = totientes_ate(100)
        for n in range(1, 101):
            soma = sum(valores[d] for d in range(1, n + 1) if n % d == 0)
            self.assertEqual(soma, n)

    def test_limite_negativo(self):
        with self.assertRaises(ValueError):
            totientes_ate(-1)


if __name__ == "__main__":
    unittest.main()
