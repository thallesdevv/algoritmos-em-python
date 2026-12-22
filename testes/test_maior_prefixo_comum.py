import unittest

from algoritmos.maior_prefixo_comum import maior_prefixo_comum


class TestMaiorPrefixoComum(unittest.TestCase):
    def test_prefixo_parcial(self):
        self.assertEqual(maior_prefixo_comum(["casa", "carro", "cavalo"]), "ca")

    def test_sem_prefixo_comum(self):
        self.assertEqual(maior_prefixo_comum(["sol", "lua", "mar"]), "")

    def test_um_texto_e_prefixo_dos_outros(self):
        self.assertEqual(maior_prefixo_comum(["flor", "floresta"]), "flor")
        self.assertEqual(maior_prefixo_comum(["floresta", "flor"]), "flor")

    def test_sequencia_vazia(self):
        self.assertEqual(maior_prefixo_comum([]), "")

    def test_um_elemento(self):
        self.assertEqual(maior_prefixo_comum(["python"]), "python")

    def test_textos_duplicados(self):
        self.assertEqual(maior_prefixo_comum(["abc", "abc", "abc"]), "abc")

    def test_contem_texto_vazio(self):
        self.assertEqual(maior_prefixo_comum(["abc", ""]), "")
        self.assertEqual(maior_prefixo_comum(["", "abc"]), "")

    def test_diferenca_apenas_no_ultimo_texto(self):
        self.assertEqual(maior_prefixo_comum(["abcd", "abcd", "abxd"]), "ab")

    def test_diferencia_maiusculas_e_minusculas(self):
        self.assertEqual(maior_prefixo_comum(["Casa", "casa"]), "")

    def test_acentos(self):
        self.assertEqual(maior_prefixo_comum(("ação", "açúcar")), "aç")

    def test_entradas_invalidas(self):
        for entrada in ("texto", ["abc", 1], [None]):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    maior_prefixo_comum(entrada)


if __name__ == "__main__":
    unittest.main()
