import unittest

from algoritmos.conversao_de_base import converter_base, de_inteiro, para_inteiro


class TestConversaoDeBase(unittest.TestCase):
    def test_conversoes_comuns(self):
        self.assertEqual(converter_base("1010", 2, 10), "10")
        self.assertEqual(converter_base("255", 10, 16), "FF")
        self.assertEqual(converter_base("755", 8, 2), "111101101")

    def test_zero(self):
        self.assertEqual(de_inteiro(0, 2), "0")
        self.assertEqual(converter_base("-0", 10, 2), "0")

    def test_negativos_e_sinal_positivo(self):
        self.assertEqual(converter_base("-10", 10, 2), "-1010")
        self.assertEqual(para_inteiro("+7", 8), 7)

    def test_minusculas_e_zeros_a_esquerda(self):
        self.assertEqual(para_inteiro("ff", 16), 255)
        self.assertEqual(converter_base("000fF", 16, 16), "FF")

    def test_base_maxima(self):
        self.assertEqual(para_inteiro("Z", 36), 35)
        self.assertEqual(de_inteiro(36, 36), "10")

    def test_ida_e_volta_em_todas_as_bases(self):
        for base in range(2, 37):
            for numero in (-1000, -1, 0, 1, base - 1, base, 123456789):
                with self.subTest(base=base, numero=numero):
                    texto = de_inteiro(numero, base)
                    self.assertEqual(para_inteiro(texto, base), numero)
                    self.assertEqual(int(texto, base), numero)

    def test_digito_invalido(self):
        for numero, base in (("102", 2), ("G", 16), ("1 0", 10), ("--1", 10), ("1.5", 10)):
            with self.subTest(numero=numero, base=base):
                with self.assertRaises(ValueError):
                    para_inteiro(numero, base)

    def test_numero_sem_digitos(self):
        for numero in ("", "-", "+"):
            with self.subTest(numero=numero):
                with self.assertRaises(ValueError):
                    para_inteiro(numero, 10)

    def test_base_invalida(self):
        for base in (-2, 0, 1, 37):
            with self.subTest(base=base):
                with self.assertRaises(ValueError):
                    para_inteiro("1", base)
                with self.assertRaises(ValueError):
                    de_inteiro(1, base)


if __name__ == "__main__":
    unittest.main()
