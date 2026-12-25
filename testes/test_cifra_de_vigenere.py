import unittest

from algoritmos import cifra_de_cesar
from algoritmos.cifra_de_vigenere import cifrar, decifrar


class TestCifraDeVigenere(unittest.TestCase):
    def test_exemplo_classico(self):
        self.assertEqual(cifrar("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")
        self.assertEqual(decifrar("LXFOPVEFRNHR", "LEMON"), "ATTACKATDAWN")

    def test_texto_vazio(self):
        self.assertEqual(cifrar("", "chave"), "")
        self.assertEqual(decifrar("", "chave"), "")

    def test_uma_letra_da_a_volta_no_alfabeto(self):
        self.assertEqual(cifrar("z", "b"), "a")
        self.assertEqual(decifrar("a", "b"), "z")

    def test_preserva_maiusculas_e_minusculas(self):
        self.assertEqual(cifrar("AtTaCk", "lemon"), "LxFoPv")

    def test_chave_nao_diferencia_maiusculas(self):
        self.assertEqual(cifrar("segredo", "ChAvE"), cifrar("segredo", "chave"))

    def test_outros_caracteres_nao_consomem_a_chave(self):
        self.assertEqual(cifrar("a a-a1a", "abc"), "a b-c1a")

    def test_letras_acentuadas_ficam_intactas(self):
        self.assertEqual(cifrar("ação", "b"), "bçãp")

    def test_chave_maior_que_o_texto(self):
        self.assertEqual(cifrar("aa", "bcdef"), "bc")

    def test_chave_de_uma_letra_equivale_a_cesar(self):
        texto = "Ataque ao amanhecer!"
        self.assertEqual(cifrar(texto, "d"), cifra_de_cesar.cifrar(texto, 3))

    def test_chave_so_com_a_nao_altera_o_texto(self):
        self.assertEqual(cifrar("Bom dia", "aaa"), "Bom dia")

    def test_ida_e_volta(self):
        texto = "O rato roeu a roupa do rei de Roma, às 10h!"
        for chave in ("a", "z", "rei", "Paralelepipedo"):
            with self.subTest(chave=chave):
                self.assertEqual(decifrar(cifrar(texto, chave), chave), texto)

    def test_chave_invalida(self):
        for chave in ("", "duas palavras", "abc1", "ação"):
            for funcao in (cifrar, decifrar):
                with self.subTest(chave=chave, funcao=funcao.__name__):
                    with self.assertRaises(ValueError):
                        funcao("texto", chave)


if __name__ == "__main__":
    unittest.main()
