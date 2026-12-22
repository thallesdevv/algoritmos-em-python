import unittest

from algoritmos.fibonacci import fibonacci_iterativo, fibonacci_memoizado

VERSOES = (fibonacci_memoizado, fibonacci_iterativo)


class TestFibonacci(unittest.TestCase):
    def test_casos_base(self):
        for fibonacci in VERSOES:
            with self.subTest(versao=fibonacci.__name__):
                self.assertEqual(fibonacci(0), 0)
                self.assertEqual(fibonacci(1), 1)

    def test_primeiros_termos(self):
        esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for fibonacci in VERSOES:
            with self.subTest(versao=fibonacci.__name__):
                self.assertEqual([fibonacci(n) for n in range(11)], esperado)

    def test_termo_grande(self):
        # Sem memoização, este termo levaria um tempo inviável.
        for fibonacci in VERSOES:
            with self.subTest(versao=fibonacci.__name__):
                self.assertEqual(fibonacci(100), 354224848179261915075)

    def test_negativo_levanta_erro(self):
        for fibonacci in VERSOES:
            for n in (-1, -10):
                with self.subTest(versao=fibonacci.__name__, n=n):
                    with self.assertRaises(ValueError):
                        fibonacci(n)

    def test_memo_guarda_e_reaproveita_termos(self):
        memo = {}
        self.assertEqual(fibonacci_memoizado(6, memo), 8)
        self.assertEqual(memo, {2: 1, 3: 2, 4: 3, 5: 5, 6: 8})
        # Valores falsos de propósito: mostram que o memo é consultado.
        self.assertEqual(fibonacci_memoizado(12, {10: 100, 11: 200}), 300)

    def test_chamadas_sem_memo_sao_independentes(self):
        fibonacci_memoizado(12, {10: 100, 11: 200})
        self.assertEqual(fibonacci_memoizado(12), 144)

    def test_iterativo_passa_do_limite_de_recursao(self):
        # Identidade: F(2k) = F(k) * (2 * F(k + 1) - F(k)).
        a, b = fibonacci_iterativo(2500), fibonacci_iterativo(2501)
        self.assertEqual(fibonacci_iterativo(5000), a * (2 * b - a))


if __name__ == "__main__":
    unittest.main()
