import unittest

from algoritmos.cifra_de_cesar import cifrar, decifrar


class TestCifraDeCesar(unittest.TestCase):
    def test_cifra_texto_conhecido(self):
        self.assertEqual(cifrar("abc", 3), "def")

    def test_volta_ao_inicio_do_alfabeto(self):
        self.assertEqual(cifrar("xyz XYZ", 3), "abc ABC")

    def test_preserva_maiusculas_e_outros_caracteres(self):
        self.assertEqual(cifrar("Olá, Mundo 123!", 1), "Pmá, Nvoep 123!")

    def test_texto_vazio(self):
        self.assertEqual(cifrar("", 5), "")
        self.assertEqual(decifrar("", 5), "")

    def test_um_caractere(self):
        self.assertEqual(cifrar("z", 1), "a")

    def test_deslocamento_negativo(self):
        self.assertEqual(cifrar("abc", -3), "xyz")

    def test_deslocamento_zero_ou_multiplo_de_26(self):
        for deslocamento in (0, 26, -26, 52):
            with self.subTest(deslocamento=deslocamento):
                self.assertEqual(cifrar("Python", deslocamento), "Python")

    def test_deslocamento_maior_que_o_alfabeto(self):
        self.assertEqual(cifrar("abc", 29), cifrar("abc", 3))

    def test_decifrar_desfaz_cifrar(self):
        texto = "A ligeira raposa marrom saltou sobre o cachorro."
        for deslocamento in range(-30, 31):
            with self.subTest(deslocamento=deslocamento):
                self.assertEqual(
                    decifrar(cifrar(texto, deslocamento), deslocamento), texto
                )

    def test_deslocamento_invalido(self):
        for deslocamento in (1.5, "3", None, True):
            with self.subTest(deslocamento=deslocamento):
                with self.assertRaises(ValueError):
                    cifrar("abc", deslocamento)
                with self.assertRaises(ValueError):
                    decifrar("abc", deslocamento)


if __name__ == "__main__":
    unittest.main()
