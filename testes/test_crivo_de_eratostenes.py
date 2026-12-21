import unittest

from algoritmos.crivo_de_eratostenes import crivo_de_eratostenes


class TestCrivoDeEratostenes(unittest.TestCase):
    def test_primos_ate_trinta(self):
        self.assertEqual(
            crivo_de_eratostenes(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        )

    def test_limites_sem_primos(self):
        self.assertEqual(crivo_de_eratostenes(0), [])
        self.assertEqual(crivo_de_eratostenes(1), [])

    def test_menor_primo(self):
        self.assertEqual(crivo_de_eratostenes(2), [2])

    def test_limite_primo_e_incluido(self):
        self.assertEqual(crivo_de_eratostenes(13), [2, 3, 5, 7, 11, 13])

    def test_limite_quadrado_de_primo_e_excluido(self):
        self.assertEqual(crivo_de_eratostenes(9), [2, 3, 5, 7])
        self.assertNotIn(49, crivo_de_eratostenes(49))

    def test_quantidade_de_primos_conhecida(self):
        self.assertEqual(len(crivo_de_eratostenes(1000)), 168)
        self.assertEqual(len(crivo_de_eratostenes(100_000)), 9592)

    def test_compara_com_divisao_por_tentativa(self):
        esperado = [
            n for n in range(2, 501) if all(n % d != 0 for d in range(2, n))
        ]
        self.assertEqual(crivo_de_eratostenes(500), esperado)

    def test_limite_negativo(self):
        with self.assertRaises(ValueError):
            crivo_de_eratostenes(-1)

    def test_limite_nao_inteiro(self):
        for invalido in (10.0, "10", None, True):
            with self.subTest(limite=invalido):
                with self.assertRaises(ValueError):
                    crivo_de_eratostenes(invalido)


if __name__ == "__main__":
    unittest.main()
