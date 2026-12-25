import unittest

from algoritmos.cifra_de_playfair import (
    ALFABETO,
    cifrar,
    decifrar,
    montar_grade,
    separar_em_pares,
)


class TestCifraDePlayfair(unittest.TestCase):
    def test_exemplo_classico(self):
        cifrado = cifrar("Hide the gold in the tree stump", "playfair example")
        self.assertEqual(cifrado, "BMODZBXDNABEKUDMUIXMMOUVIF")
        self.assertEqual(
            decifrar(cifrado, "playfair example"), "HIDETHEGOLDINTHETREXESTUMP"
        )

    def test_grade_tem_todas_as_letras_uma_vez(self):
        grade = montar_grade("Jujuba com açúcar")
        self.assertTrue(grade.startswith("IUBACOMR"))
        self.assertEqual(len(grade), 25)
        self.assertEqual(set(grade), set(ALFABETO))

    def test_mesma_linha_da_a_volta(self):
        self.assertEqual(cifrar("de", "a"), "EA")
        self.assertEqual(decifrar("EA", "a"), "DE")

    def test_mesma_coluna_da_a_volta(self):
        self.assertEqual(cifrar("qv", "a"), "VA")
        self.assertEqual(decifrar("VA", "a"), "QV")

    def test_retangulo(self):
        self.assertEqual(cifrar("ag", "a"), "BF")
        self.assertEqual(decifrar("BF", "a"), "AG")

    def test_letras_repetidas_e_tamanho_impar(self):
        self.assertEqual(separar_em_pares("carro"), ["CA", "RX", "RO"])
        self.assertEqual(separar_em_pares("aaa"), ["AX", "AX", "AX"])
        self.assertEqual(separar_em_pares("a"), ["AX"])

    def test_letra_x_usa_q_como_enchimento(self):
        self.assertEqual(separar_em_pares("xx"), ["XQ", "XQ"])
        self.assertEqual(separar_em_pares("fax"), ["FA", "XQ"])

    def test_repetidas_em_pares_diferentes_nao_sao_separadas(self):
        self.assertEqual(separar_em_pares("asso"), ["AS", "SO"])

    def test_acentos_pontuacao_e_j(self):
        self.assertEqual(cifrar("Já é, 1 ação!", "chave"), cifrar("iaeacao", "CHAVE"))

    def test_texto_vazio(self):
        self.assertEqual(cifrar("", "chave"), "")
        self.assertEqual(cifrar("123 !", "chave"), "")
        self.assertEqual(decifrar("", "chave"), "")

    def test_ida_e_volta_com_todos_os_pares(self):
        for primeira in ALFABETO:
            for segunda in ALFABETO:
                if primeira != segunda:
                    par = primeira + segunda
                    self.assertEqual(decifrar(cifrar(par, "segredo"), "segredo"), par)

    def test_chave_sem_letras(self):
        for chave in ("", "123", " !"):
            with self.assertRaises(ValueError):
                cifrar("texto", chave)
            with self.assertRaises(ValueError):
                decifrar("ABCD", chave)

    def test_texto_cifrado_invalido(self):
        with self.assertRaises(ValueError):
            decifrar("ABC", "chave")
        with self.assertRaises(ValueError):
            decifrar("AABC", "chave")

    def test_letra_fora_do_alfabeto_latino(self):
        with self.assertRaises(ValueError):
            cifrar("привет", "chave")


if __name__ == "__main__":
    unittest.main()
