import unittest

from algoritmos.logaritmo_discreto import logaritmo_discreto


def busca_direta(base, alvo, modulo):
    valor = 1 % modulo
    for expoente in range(modulo + 1):
        if valor == alvo % modulo:
            return expoente
        valor = valor * base % modulo
    return None


class TestLogaritmoDiscreto(unittest.TestCase):
    def test_modulo_primo(self):
        self.assertEqual(logaritmo_discreto(5, 8, 23), 6)
        self.assertEqual(logaritmo_discreto(3, 13, 17), 4)

    def test_alvo_um_tem_expoente_zero(self):
        self.assertEqual(logaritmo_discreto(5, 1, 23), 0)
        self.assertEqual(logaritmo_discreto(6, 1, 28), 0)

    def test_sem_solucao(self):
        self.assertIsNone(logaritmo_discreto(2, 3, 7))
        self.assertIsNone(logaritmo_discreto(4, 3, 8))

    def test_base_e_modulo_com_fator_comum(self):
        self.assertEqual(logaritmo_discreto(2, 0, 8), 3)
        self.assertEqual(logaritmo_discreto(6, 8, 28), 2)

    def test_base_zero(self):
        self.assertEqual(logaritmo_discreto(0, 0, 5), 1)
        self.assertEqual(logaritmo_discreto(0, 1, 5), 0)
        self.assertIsNone(logaritmo_discreto(0, 2, 5))

    def test_modulo_um(self):
        self.assertEqual(logaritmo_discreto(7, 3, 1), 0)

    def test_negativos_sao_reduzidos(self):
        self.assertEqual(logaritmo_discreto(-2, -8, 11), 3)

    def test_igual_a_busca_direta(self):
        for modulo in range(1, 31):
            for base in range(modulo):
                for alvo in range(modulo):
                    with self.subTest(base=base, alvo=alvo, modulo=modulo):
                        self.assertEqual(
                            logaritmo_discreto(base, alvo, modulo),
                            busca_direta(base, alvo, modulo),
                        )

    def test_modulo_grande(self):
        # 5 é raiz primitiva de 10^9 + 7, então o expoente é único.
        modulo = 10**9 + 7
        alvo = pow(5, 123456789, modulo)
        self.assertEqual(logaritmo_discreto(5, alvo, modulo), 123456789)

    def test_modulo_invalido(self):
        for modulo in (0, -7):
            with self.assertRaises(ValueError):
                logaritmo_discreto(2, 1, modulo)


if __name__ == "__main__":
    unittest.main()
