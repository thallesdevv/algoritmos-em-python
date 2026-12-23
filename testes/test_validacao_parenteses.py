import unittest

from algoritmos.validacao_parenteses import parenteses_balanceados, posicao_do_erro


class TestParentesesBalanceados(unittest.TestCase):
    def test_balanceados(self):
        for texto in ("()", "()[]{}", "{[()]}", "((()))"):
            with self.subTest(texto=texto):
                self.assertTrue(parenteses_balanceados(texto))

    def test_ordem_cruzada(self):
        self.assertFalse(parenteses_balanceados("([)]"))

    def test_texto_vazio(self):
        self.assertTrue(parenteses_balanceados(""))

    def test_um_unico_simbolo(self):
        for texto in "()[]{}":
            with self.subTest(texto=texto):
                self.assertFalse(parenteses_balanceados(texto))

    def test_ignora_outros_caracteres(self):
        self.assertTrue(parenteses_balanceados("f(x[0]) + {y: -1}"))
        self.assertTrue(parenteses_balanceados("sem símbolos"))

    def test_mesma_quantidade_mas_ordem_errada(self):
        self.assertFalse(parenteses_balanceados(")("))

    def test_aninhamento_profundo(self):
        self.assertTrue(parenteses_balanceados("(" * 10_000 + ")" * 10_000))

    def test_entrada_invalida(self):
        for entrada in (None, 123, ["(", ")"]):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    parenteses_balanceados(entrada)


class TestPosicaoDoErro(unittest.TestCase):
    def test_sem_erro(self):
        self.assertEqual(posicao_do_erro("(a)[b]"), -1)

    def test_fechamento_incorreto(self):
        self.assertEqual(posicao_do_erro("(a]"), 2)

    def test_fechamento_sobrando(self):
        self.assertEqual(posicao_do_erro("())"), 2)

    def test_abertura_sem_fechamento(self):
        self.assertEqual(posicao_do_erro("()(["), 2)


if __name__ == "__main__":
    unittest.main()
