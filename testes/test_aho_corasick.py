import random
import unittest

from algoritmos.aho_corasick import AhoCorasick, buscar_padroes


class TestAhoCorasick(unittest.TestCase):
    def test_exemplo_classico(self):
        automato = AhoCorasick(["he", "she", "his", "hers"])
        self.assertEqual(
            automato.buscar("ushers"), [(1, "she"), (2, "he"), (2, "hers")]
        )

    def test_padrao_dentro_de_outro_que_nao_se_completa(self):
        self.assertEqual(AhoCorasick(["abcd", "bc"]).buscar("abcx"), [(1, "bc")])

    def test_link_de_saida_pula_no_sem_padrao(self):
        # A falha de "xabc" é "abc", que só é prefixo de "abcd"; "c" vem depois.
        automato = AhoCorasick(["xabc", "abcd", "c"])
        self.assertEqual(automato.buscar("xabc"), [(0, "xabc"), (3, "c")])

    def test_automato_pode_ser_reutilizado(self):
        automato = AhoCorasick(["ab"])
        self.assertEqual(automato.buscar("a"), [])
        self.assertEqual(automato.buscar("b"), [])
        self.assertEqual(automato.buscar("ab"), [(0, "ab")])

    def test_padroes_repetidos_contam_uma_vez(self):
        self.assertEqual(AhoCorasick(["a", "a"]).buscar("a"), [(0, "a")])

    def test_texto_vazio(self):
        self.assertEqual(AhoCorasick(["a"]).buscar(""), [])

    def test_sem_padroes(self):
        with self.assertRaises(ValueError):
            AhoCorasick([])

    def test_padrao_vazio(self):
        with self.assertRaises(ValueError):
            AhoCorasick(["a", ""])


class TestBuscarPadroes(unittest.TestCase):
    def test_ocorrencias_sobrepostas(self):
        self.assertEqual(
            buscar_padroes("aaaa", ["aa", "aaa"]), {"aa": [0, 1, 2], "aaa": [0, 1]}
        )

    def test_padrao_ausente_ou_maior_que_o_texto(self):
        self.assertEqual(buscar_padroes("ab", ["x", "abc"]), {"x": [], "abc": []})

    def test_acentos_e_maiusculas(self):
        self.assertEqual(
            buscar_padroes("Ação, reação", ["ação", "Ação"]),
            {"ação": [8], "Ação": [0]},
        )

    def test_aceita_gerador(self):
        self.assertEqual(buscar_padroes("ab", (p for p in "ab")), {"a": [0], "b": [1]})

    def test_sem_padroes(self):
        with self.assertRaises(ValueError):
            buscar_padroes("texto", [])

    def test_igual_a_busca_ingenua(self):
        gerador = random.Random(42)
        for _ in range(500):
            texto = "".join(gerador.choices("abc", k=gerador.randint(0, 40)))
            padroes = [
                "".join(gerador.choices("abc", k=gerador.randint(1, 5)))
                for _ in range(gerador.randint(1, 8))
            ]
            esperado = {
                padrao: [i for i in range(len(texto)) if texto.startswith(padrao, i)]
                for padrao in padroes
            }
            with self.subTest(texto=texto, padroes=padroes):
                self.assertEqual(buscar_padroes(texto, padroes), esperado)


if __name__ == "__main__":
    unittest.main()
