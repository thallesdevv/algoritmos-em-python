import unittest

from algoritmos.potencia_rapida import potencia_modular, potencia_rapida


class TestPotenciaRapida(unittest.TestCase):
    def test_compara_com_operador_nativo(self):
        for base in range(-5, 6):
            for expoente in range(20):
                with self.subTest(base=base, expoente=expoente):
                    self.assertEqual(potencia_rapida(base, expoente), base**expoente)

    def test_expoente_zero(self):
        self.assertEqual(potencia_rapida(7, 0), 1)
        self.assertEqual(potencia_rapida(0, 0), 1)

    def test_expoente_grande(self):
        self.assertEqual(potencia_rapida(3, 1000), 3**1000)

    def test_expoente_negativo(self):
        self.assertAlmostEqual(potencia_rapida(2, -3), 0.125)
        self.assertAlmostEqual(potencia_rapida(-2, -3), -0.125)

    def test_base_decimal(self):
        self.assertAlmostEqual(potencia_rapida(1.5, 3), 3.375)

    def test_zero_com_expoente_negativo(self):
        with self.assertRaises(ValueError):
            potencia_rapida(0, -1)

    def test_expoente_nao_inteiro(self):
        with self.assertRaises(ValueError):
            potencia_rapida(2, 0.5)


class TestPotenciaModular(unittest.TestCase):
    def test_compara_com_pow_nativo(self):
        for base in range(-5, 6):
            for expoente in range(12):
                for modulo in range(1, 10):
                    with self.subTest(base=base, expoente=expoente, modulo=modulo):
                        self.assertEqual(
                            potencia_modular(base, expoente, modulo),
                            pow(base, expoente, modulo),
                        )

    def test_expoente_enorme(self):
        # Pequeno teorema de Fermat: a^(p-1) = 1 (mod p) para p primo.
        primo = 1_000_000_007
        self.assertEqual(potencia_modular(2, primo - 1, primo), 1)

    def test_modulo_um(self):
        self.assertEqual(potencia_modular(5, 0, 1), 0)

    def test_entradas_invalidas(self):
        for argumentos in [(2, -1, 5), (2, 3, 0), (2, 3, -5), (2.5, 3, 5)]:
            with self.subTest(argumentos=argumentos):
                with self.assertRaises(ValueError):
                    potencia_modular(*argumentos)


if __name__ == "__main__":
    unittest.main()
