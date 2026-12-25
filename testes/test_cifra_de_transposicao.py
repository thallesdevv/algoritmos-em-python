import unittest

from algoritmos.cifra_de_transposicao import cifrar, decifrar


class TestCifraDeTransposicao(unittest.TestCase):
    def test_exemplo_classico(self):
        original = "WEAREDISCOVEREDFLEEATONCE"
        cifrado = "EVLNACDTESEAROFODEECWIREE"
        self.assertEqual(cifrar(original, "ZEBRAS"), cifrado)
        self.assertEqual(decifrar(cifrado, "ZEBRAS"), original)

    def test_grade_completa(self):
        self.assertEqual(cifrar("abcdef", "cab"), "becfad")
        self.assertEqual(decifrar("becfad", "cab"), "abcdef")

    def test_texto_vazio(self):
        self.assertEqual(cifrar("", "chave"), "")
        self.assertEqual(decifrar("", "chave"), "")

    def test_um_caractere(self):
        self.assertEqual(cifrar("x", "chave"), "x")
        self.assertEqual(decifrar("x", "chave"), "x")

    def test_chave_de_uma_letra_nao_altera_o_texto(self):
        self.assertEqual(cifrar("segredo", "k"), "segredo")
        self.assertEqual(decifrar("segredo", "k"), "segredo")

    def test_texto_menor_que_a_chave(self):
        self.assertEqual(cifrar("abc", "zyxw"), "cba")
        self.assertEqual(decifrar("cba", "zyxw"), "abc")

    def test_letras_repetidas_na_chave(self):
        self.assertEqual(cifrar("abcdef", "bab"), "beadcf")
        self.assertEqual(decifrar("beadcf", "bab"), "abcdef")

    def test_chave_nao_diferencia_maiusculas(self):
        self.assertEqual(cifrar("mensagem", "ChAvE"), cifrar("mensagem", "chave"))

    def test_espacos_pontuacao_e_acentos_sao_transpostos(self):
        self.assertEqual(cifrar("Olá, você!", "ba"), "l,vc!Oá oê")

    def test_ida_e_volta_com_varios_tamanhos(self):
        texto = "Ataque ao amanhecer, sem demora!"
        for chave in ("a", "ba", "banana", "Python", "transposicao"):
            for tamanho in range(len(texto) + 1):
                with self.subTest(chave=chave, tamanho=tamanho):
                    trecho = texto[:tamanho]
                    self.assertEqual(decifrar(cifrar(trecho, chave), chave), trecho)

    def test_chave_invalida(self):
        for chave in ("", "abc1", "duas palavras", "maçã"):
            with self.subTest(chave=chave):
                with self.assertRaises(ValueError):
                    cifrar("texto", chave)
                with self.assertRaises(ValueError):
                    decifrar("texto", chave)


if __name__ == "__main__":
    unittest.main()
