import random
import unittest

from algoritmos.boyer_moore_horspool import buscar_todas, tabela_de_saltos


class TestTabelaDeSaltos(unittest.TestCase):
    def test_usa_a_ultima_ocorrencia_antes_do_fim(self):
        self.assertEqual(tabela_de_saltos("abcab"), {"a": 1, "b": 3, "c": 2})

    def test_padrao_de_um_caractere(self):
        self.assertEqual(tabela_de_saltos("a"), {})


class TestBuscarTodas(unittest.TestCase):
    def test_inicio_meio_e_fim(self):
        self.assertEqual(buscar_todas("sol e sol e sol", "sol"), [0, 6, 12])

    def test_ocorrencias_sobrepostas(self):
        self.assertEqual(buscar_todas("aaaa", "aa"), [0, 1, 2])

    def test_padrao_ausente(self):
        self.assertEqual(buscar_todas("algoritmo", "xyz"), [])

    def test_padrao_igual_ao_texto(self):
        self.assertEqual(buscar_todas("python", "python"), [0])

    def test_padrao_maior_que_o_texto(self):
        self.assertEqual(buscar_todas("oi", "oito"), [])

    def test_texto_vazio(self):
        self.assertEqual(buscar_todas("", "a"), [])

    def test_um_caractere(self):
        self.assertEqual(buscar_todas("arara", "a"), [0, 2, 4])

    def test_acentos_e_maiusculas(self):
        self.assertEqual(buscar_todas("Ação, ação, reação", "ação"), [6, 14])

    def test_padrao_vazio(self):
        with self.assertRaises(ValueError):
            buscar_todas("texto", "")

    def test_igual_a_busca_ingenua(self):
        gerador = random.Random(42)
        for _ in range(500):
            texto = "".join(gerador.choices("abc", k=gerador.randint(0, 40)))
            padrao = "".join(gerador.choices("abc", k=gerador.randint(1, 5)))
            esperado = [
                i for i in range(len(texto)) if texto.startswith(padrao, i)
            ]
            with self.subTest(texto=texto, padrao=padrao):
                self.assertEqual(buscar_todas(texto, padrao), esperado)


if __name__ == "__main__":
    unittest.main()
