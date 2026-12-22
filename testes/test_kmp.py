import unittest
from itertools import product

from algoritmos.kmp import buscar_padrao, tabela_de_prefixos


class TestTabelaDePrefixos(unittest.TestCase):
    def test_padrao_com_repeticao(self):
        self.assertEqual(tabela_de_prefixos("ababaca"), [0, 0, 1, 2, 3, 0, 1])

    def test_recuo_em_mais_de_um_passo(self):
        self.assertEqual(tabela_de_prefixos("aabaaab"), [0, 1, 0, 1, 2, 2, 3])

    def test_sem_repeticao_e_vazio(self):
        self.assertEqual(tabela_de_prefixos("abc"), [0, 0, 0])
        self.assertEqual(tabela_de_prefixos(""), [])


class TestBuscarPadrao(unittest.TestCase):
    def test_varias_ocorrencias(self):
        self.assertEqual(buscar_padrao("abracadabra", "abra"), [0, 7])

    def test_ocorrencias_sobrepostas(self):
        self.assertEqual(buscar_padrao("abababa", "aba"), [0, 2, 4])

    def test_padrao_ausente(self):
        self.assertEqual(buscar_padrao("banana", "nab"), [])

    def test_texto_vazio(self):
        self.assertEqual(buscar_padrao("", "a"), [])

    def test_um_caractere(self):
        self.assertEqual(buscar_padrao("a", "a"), [0])

    def test_padrao_igual_ou_maior_que_o_texto(self):
        self.assertEqual(buscar_padrao("casa", "casa"), [0])
        self.assertEqual(buscar_padrao("casa", "casas"), [])

    def test_acentos_e_maiusculas(self):
        self.assertEqual(buscar_padrao("Ação, ação", "ação"), [6])

    def test_padrao_vazio(self):
        with self.assertRaises(ValueError):
            buscar_padrao("texto", "")

    def test_equivale_a_busca_ingenua(self):
        padroes = [
            "".join(letras)
            for tamanho in range(1, 5)
            for letras in product("ab", repeat=tamanho)
        ]
        for letras in product("ab", repeat=8):
            texto = "".join(letras)
            for padrao in padroes:
                esperado = [
                    i for i in range(len(texto)) if texto.startswith(padrao, i)
                ]
                with self.subTest(texto=texto, padrao=padrao):
                    self.assertEqual(buscar_padrao(texto, padrao), esperado)


if __name__ == "__main__":
    unittest.main()
