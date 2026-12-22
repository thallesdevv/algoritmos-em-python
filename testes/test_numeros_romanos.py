import unittest

from algoritmos.numeros_romanos import inteiro_para_romano, romano_para_inteiro


class TestInteiroParaRomano(unittest.TestCase):
    def test_simbolos_basicos(self):
        casos = {1: "I", 5: "V", 10: "X", 50: "L", 100: "C", 500: "D", 1000: "M"}
        for numero, romano in casos.items():
            with self.subTest(numero=numero):
                self.assertEqual(inteiro_para_romano(numero), romano)

    def test_formas_subtrativas(self):
        casos = {4: "IV", 9: "IX", 40: "XL", 90: "XC", 400: "CD", 900: "CM"}
        for numero, romano in casos.items():
            with self.subTest(numero=numero):
                self.assertEqual(inteiro_para_romano(numero), romano)

    def test_numeros_compostos(self):
        self.assertEqual(inteiro_para_romano(1994), "MCMXCIV")
        self.assertEqual(inteiro_para_romano(2026), "MMXXVI")
        self.assertEqual(inteiro_para_romano(3888), "MMMDCCCLXXXVIII")

    def test_limites(self):
        self.assertEqual(inteiro_para_romano(3999), "MMMCMXCIX")
        for numero in (0, -1, 4000):
            with self.subTest(numero=numero), self.assertRaises(ValueError):
                inteiro_para_romano(numero)

    def test_tipo_invalido(self):
        for numero in (1.5, "10", True, None):
            with self.subTest(numero=numero), self.assertRaises(ValueError):
                inteiro_para_romano(numero)


class TestRomanoParaInteiro(unittest.TestCase):
    def test_numeros_compostos(self):
        self.assertEqual(romano_para_inteiro("XIV"), 14)
        self.assertEqual(romano_para_inteiro("MCMXCIV"), 1994)

    def test_aceita_minusculas(self):
        self.assertEqual(romano_para_inteiro("mmxxvi"), 2026)

    def test_vazio(self):
        with self.assertRaises(ValueError):
            romano_para_inteiro("")

    def test_letras_invalidas(self):
        for romano in ("ABC", "X1", " X", "-V"):
            with self.subTest(romano=romano), self.assertRaises(ValueError):
                romano_para_inteiro(romano)

    def test_formas_nao_canonicas(self):
        for romano in ("IIII", "VV", "IC", "IIX", "IXI", "VX", "MMMM"):
            with self.subTest(romano=romano), self.assertRaises(ValueError):
                romano_para_inteiro(romano)

    def test_ida_e_volta_em_todo_o_intervalo(self):
        for numero in range(1, 4000):
            self.assertEqual(romano_para_inteiro(inteiro_para_romano(numero)), numero)


if __name__ == "__main__":
    unittest.main()
