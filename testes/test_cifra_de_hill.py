import unittest
from itertools import product
from math import gcd

from algoritmos.cifra_de_hill import (
    cifrar,
    decifrar,
    inverter_matriz,
    montar_matriz,
)


def multiplicar(a, b):
    return [
        [sum(x * y for x, y in zip(linha, coluna)) % 26 for coluna in zip(*b)]
        for linha in a
    ]


class TestCifraDeHill(unittest.TestCase):
    def test_exemplo_classico_3x3(self):
        self.assertEqual(cifrar("ACT", "GYBNQKURP"), "POH")
        self.assertEqual(decifrar("POH", "GYBNQKURP"), "ACT")

    def test_exemplo_2x2(self):
        # HE = (7, 4) -> (81, 121) = (3, 17); LP = (11, 15) -> (197, 286) = (15, 0)
        self.assertEqual(cifrar("help", "hill"), "DRPA")
        self.assertEqual(decifrar("DRPA", "hill"), "HELP")

    def test_chave_de_uma_letra(self):
        self.assertEqual(cifrar("abc", "d"), "ADG")
        self.assertEqual(decifrar("ADG", "d"), "ABC")

    def test_completa_o_ultimo_bloco(self):
        self.assertEqual(decifrar(cifrar("sol", "hill"), "hill"), "SOLX")
        self.assertEqual(decifrar(cifrar("a", "GYBNQKURP"), "GYBNQKURP"), "AXX")

    def test_blocos_repetidos_geram_cifras_repetidas(self):
        self.assertEqual(cifrar("aaaa", "hill"), "AAAA")
        self.assertEqual(cifrar("hehe", "hill"), "DRDR")

    def test_acentos_e_pontuacao(self):
        self.assertEqual(cifrar("Olá, 1 você!", "hill"), cifrar("olavoce", "HILL"))

    def test_texto_vazio(self):
        self.assertEqual(cifrar("", "hill"), "")
        self.assertEqual(cifrar("123 !", "hill"), "")
        self.assertEqual(decifrar("", "hill"), "")

    def test_inversa_sem_pivo_direto_na_coluna(self):
        # Nem 2 nem 13 têm inverso módulo 26, mas o determinante (-11) tem.
        matriz = [[2, 1], [13, 1]]
        self.assertEqual(multiplicar(matriz, inverter_matriz(matriz)), [[1, 0], [0, 1]])

    def test_inversa_com_zero_no_pivo_e_negativos(self):
        for matriz in ([[0, 1], [1, 0]], [[-1, 0], [5, -3]]):
            produto = multiplicar(matriz, inverter_matriz(matriz))
            self.assertEqual(produto, [[1, 0], [0, 1]])

    def test_inversa_existe_exatamente_quando_o_determinante_permite(self):
        valores = (0, 1, 2, 3, 4, 13, 14, 25)
        for a, b, c, d in product(valores, repeat=4):
            matriz = [[a, b], [c, d]]
            with self.subTest(matriz=matriz):
                if gcd(a * d - b * c, 26) == 1:
                    produto = multiplicar(matriz, inverter_matriz(matriz))
                    self.assertEqual(produto, [[1, 0], [0, 1]])
                else:
                    with self.assertRaises(ValueError):
                        inverter_matriz(matriz)

    def test_inverter_nao_altera_a_matriz_original(self):
        matriz = [[7, 8], [11, 11]]
        inverter_matriz(matriz)
        self.assertEqual(matriz, [[7, 8], [11, 11]])

    def test_matriz_que_nao_e_quadrada(self):
        for matriz in ([], [[1, 2]], [[1, 2], [3]]):
            with self.assertRaises(ValueError):
                inverter_matriz(matriz)

    def test_chave_com_tamanho_invalido(self):
        for chave in ("", "123", "ab", "abcde"):
            with self.assertRaises(ValueError):
                montar_matriz(chave)

    def test_chave_sem_inversa(self):
        for chave in ("aaaa", "bbbb", "c", "n"):
            with self.assertRaises(ValueError):
                cifrar("texto", chave)
            with self.assertRaises(ValueError):
                decifrar("ABCD", chave)

    def test_texto_cifrado_com_tamanho_invalido(self):
        with self.assertRaises(ValueError):
            decifrar("ABC", "hill")

    def test_letra_fora_do_alfabeto_latino(self):
        with self.assertRaises(ValueError):
            cifrar("привет", "hill")


if __name__ == "__main__":
    unittest.main()
