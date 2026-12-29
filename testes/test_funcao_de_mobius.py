import unittest
from math import gcd

from algoritmos.funcao_de_mobius import funcao_de_mobius, mobius_ate


class TestFuncaoDeMobius(unittest.TestCase):
    def test_um(self):
        self.assertEqual(funcao_de_mobius(1), 1)

    def test_primos(self):
        for primo in (2, 3, 5, 97, 7919):
            self.assertEqual(funcao_de_mobius(primo), -1)

    def test_produto_de_primos_distintos(self):
        self.assertEqual(funcao_de_mobius(2 * 3), 1)
        self.assertEqual(funcao_de_mobius(2 * 3 * 5), -1)
        self.assertEqual(funcao_de_mobius(2 * 3 * 5 * 7), 1)

    def test_fator_repetido(self):
        for n in (4, 8, 12, 49, 50, 2 * 97 * 97):
            self.assertEqual(funcao_de_mobius(n), 0)

    def test_multiplicativa_para_coprimos(self):
        for a in range(1, 40):
            for b in range(1, 40):
                if gcd(a, b) == 1:
                    self.assertEqual(
                        funcao_de_mobius(a * b),
                        funcao_de_mobius(a) * funcao_de_mobius(b),
                    )

    def test_soma_sobre_os_divisores(self):
        # A soma de μ(d) sobre os divisores de n é 1 se n = 1, e 0 caso contrário.
        for n in range(1, 200):
            soma = sum(funcao_de_mobius(d) for d in range(1, n + 1) if n % d == 0)
            self.assertEqual(soma, 1 if n == 1 else 0)

    def test_entrada_invalida(self):
        for n in (0, -1, -30):
            with self.assertRaises(ValueError):
                funcao_de_mobius(n)


class TestMobiusAte(unittest.TestCase):
    def test_limites_pequenos(self):
        self.assertEqual(mobius_ate(0), [])
        self.assertEqual(mobius_ate(1), [1])
        self.assertEqual(mobius_ate(2), [1, -1])

    def test_igual_ao_calculo_individual(self):
        esperado = [funcao_de_mobius(n) for n in range(1, 2001)]
        self.assertEqual(mobius_ate(2000), esperado)

    def test_soma_conhecida(self):
        # Função de Mertens: M(1000) = 2.
        self.assertEqual(sum(mobius_ate(1000)), 2)

    def test_limite_negativo(self):
        with self.assertRaises(ValueError):
            mobius_ate(-1)


if __name__ == "__main__":
    unittest.main()
