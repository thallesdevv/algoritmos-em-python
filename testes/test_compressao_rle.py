import unittest

from algoritmos.compressao_rle import comprimir, descomprimir


class TestCompressaoRle(unittest.TestCase):
    def test_comprime_repeticoes(self):
        self.assertEqual(comprimir("AAABBC"), "3A2B1C")

    def test_descomprime(self):
        self.assertEqual(descomprimir("3A2B1C"), "AAABBC")

    def test_texto_vazio(self):
        self.assertEqual(comprimir(""), "")
        self.assertEqual(descomprimir(""), "")

    def test_um_caractere(self):
        self.assertEqual(comprimir("a"), "1a")
        self.assertEqual(descomprimir("1a"), "a")

    def test_sem_repeticoes(self):
        self.assertEqual(comprimir("abc"), "1a1b1c")

    def test_mesmo_caractere_em_grupos_separados(self):
        self.assertEqual(comprimir("aabaa"), "2a1b2a")

    def test_quantidade_com_varios_digitos(self):
        self.assertEqual(comprimir("z" * 105), "105z")
        self.assertEqual(descomprimir("105z"), "z" * 105)

    def test_ida_e_volta(self):
        for texto in ["aaAA  bb", "ççãã\n\n!", "--++--", "²²x"]:
            with self.subTest(texto=texto):
                self.assertEqual(descomprimir(comprimir(texto)), texto)

    def test_comprimir_rejeita_digitos(self):
        for texto in ["1", "aa3", "a0b"]:
            with self.subTest(texto=texto):
                with self.assertRaises(ValueError):
                    comprimir(texto)

    def test_descomprimir_rejeita_formato_invalido(self):
        for comprimido in ["A", "3", "2AB", "2A3", "0A", "02A"]:
            with self.subTest(comprimido=comprimido):
                with self.assertRaises(ValueError):
                    descomprimir(comprimido)


if __name__ == "__main__":
    unittest.main()
