import unittest
from itertools import product

from algoritmos.rabin_karp import buscar_padrao, calcular_hash


class TestCalcularHash(unittest.TestCase):
    def test_valor_conhecido(self):
        self.assertEqual(calcular_hash("ab"), 97 * 256 + 98)
        self.assertEqual(calcular_hash("ab", modulo=101), 84)

    def test_ordem_dos_caracteres_importa(self):
        self.assertNotEqual(calcular_hash("ab"), calcular_hash("ba"))

    def test_texto_vazio(self):
        self.assertEqual(calcular_hash(""), 0)

    def test_modulo_invalido(self):
        with self.assertRaises(ValueError):
            calcular_hash("ab", modulo=0)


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

    def test_padrao_longo(self):
        padrao = "abc" * 50
        self.assertEqual(buscar_padrao("xy" + padrao + "z", padrao), [2])

    def test_colisoes_nao_geram_falsos_positivos(self):
        # Com módulo 1, todos os hashes são iguais a zero.
        self.assertEqual(buscar_padrao("abracadabra", "abra", modulo=1), [0, 7])
        self.assertEqual(buscar_padrao("banana", "nab", modulo=1), [])

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            buscar_padrao("texto", "")
        with self.assertRaises(ValueError):
            buscar_padrao("texto", "t", modulo=0)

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
