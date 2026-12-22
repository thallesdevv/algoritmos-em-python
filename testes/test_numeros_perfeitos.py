import unittest

from algoritmos.numeros_perfeitos import (
    eh_perfeito,
    numeros_perfeitos,
    soma_divisores_proprios,
)


class TestNumerosPerfeitos(unittest.TestCase):
    def test_soma_divisores_proprios(self):
        self.assertEqual(soma_divisores_proprios(1), 0)
        self.assertEqual(soma_divisores_proprios(7), 1)
        self.assertEqual(soma_divisores_proprios(12), 16)

    def test_quadrado_nao_conta_a_raiz_duas_vezes(self):
        self.assertEqual(soma_divisores_proprios(16), 15)
        self.assertEqual(soma_divisores_proprios(36), 55)

    def test_reconhece_perfeitos(self):
        for n in (6, 28, 496, 8128, 33550336):
            with self.subTest(n=n):
                self.assertTrue(eh_perfeito(n))

    def test_rejeita_nao_perfeitos(self):
        for n in (1, 2, 12, 27, 29, 495):
            with self.subTest(n=n):
                self.assertFalse(eh_perfeito(n))

    def test_lista_inclui_o_limite(self):
        self.assertEqual(numeros_perfeitos(27), [6])
        self.assertEqual(numeros_perfeitos(28), [6, 28])

    def test_lista_vazia_para_limite_pequeno(self):
        self.assertEqual(numeros_perfeitos(0), [])
        self.assertEqual(numeros_perfeitos(5), [])

    def test_lista_coincide_com_o_teste_individual(self):
        esperado = [n for n in range(1, 10001) if eh_perfeito(n)]
        self.assertEqual(numeros_perfeitos(10000), esperado)

    def test_limite_grande(self):
        self.assertEqual(
            numeros_perfeitos(10**12),
            [6, 28, 496, 8128, 33550336, 8589869056, 137438691328],
        )

    def test_entradas_invalidas(self):
        for n in (0, -6):
            with self.subTest(n=n):
                with self.assertRaises(ValueError):
                    soma_divisores_proprios(n)
                with self.assertRaises(ValueError):
                    eh_perfeito(n)
        with self.assertRaises(ValueError):
            numeros_perfeitos(-1)


if __name__ == "__main__":
    unittest.main()
