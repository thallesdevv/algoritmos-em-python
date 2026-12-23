import unittest

from algoritmos.trie import Trie


class TestTrie(unittest.TestCase):
    def test_insere_e_busca(self):
        trie = Trie(["casa", "caso", "bola"])
        self.assertIn("casa", trie)
        self.assertIn("bola", trie)
        self.assertNotIn("casaco", trie)
        self.assertEqual(len(trie), 3)

    def test_prefixo_nao_e_palavra(self):
        trie = Trie(["casa"])
        self.assertNotIn("cas", trie)
        self.assertTrue(trie.tem_prefixo("cas"))
        self.assertTrue(trie.inserir("cas"))
        self.assertIn("cas", trie)

    def test_trie_vazia(self):
        trie = Trie()
        self.assertEqual(len(trie), 0)
        self.assertEqual(list(trie), [])
        self.assertNotIn("a", trie)
        self.assertNotIn("", trie)
        self.assertFalse(trie.tem_prefixo(""))
        self.assertEqual(trie.com_prefixo(""), [])

    def test_duplicadas_contam_uma_vez(self):
        trie = Trie(["sol", "sol"])
        self.assertFalse(trie.inserir("sol"))
        self.assertEqual(len(trie), 1)
        self.assertEqual(list(trie), ["sol"])

    def test_com_prefixo_em_ordem(self):
        trie = Trie(["carro", "casa", "bola", "car", "carta"])
        self.assertEqual(trie.com_prefixo("car"), ["car", "carro", "carta"])
        self.assertEqual(trie.com_prefixo("x"), [])
        self.assertEqual(
            trie.com_prefixo(""), ["bola", "car", "carro", "carta", "casa"]
        )

    def test_palavra_vazia_lanca_erro(self):
        with self.assertRaises(ValueError):
            Trie().inserir("")
        with self.assertRaises(ValueError):
            Trie(["a", ""])

    def test_remover_mantem_palavras_com_prefixo_comum(self):
        trie = Trie(["mar", "maré", "mal"])
        trie.remover("mar")
        self.assertEqual(list(trie), ["mal", "maré"])
        trie.remover("maré")
        self.assertEqual(list(trie), ["mal"])
        self.assertFalse(trie.tem_prefixo("mar"))
        self.assertEqual(len(trie), 1)

    def test_remover_libera_os_nos(self):
        trie = Trie(["sol"])
        trie.remover("sol")
        self.assertEqual(len(trie), 0)
        self.assertFalse(trie.tem_prefixo("s"))
        self.assertEqual(trie._raiz.filhos, {})

    def test_remover_ausente_lanca_erro(self):
        trie = Trie(["casa"])
        for palavra in ("cas", "casas", "bola", ""):
            with self.subTest(palavra=palavra):
                with self.assertRaises(ValueError):
                    trie.remover(palavra)
        self.assertEqual(list(trie), ["casa"])

    def test_diferencia_maiusculas_e_acentos(self):
        trie = Trie(["Ana", "avó"])
        self.assertNotIn("ana", trie)
        self.assertNotIn("avo", trie)
        self.assertIn("avó", trie)

    def test_palavra_longa_nao_estoura_recursao(self):
        palavra = "a" * 5000
        trie = Trie([palavra])
        self.assertEqual(list(trie), [palavra])
        trie.remover(palavra)
        self.assertEqual(len(trie), 0)


if __name__ == "__main__":
    unittest.main()
