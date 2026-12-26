import random
import unittest

from algoritmos.funcao_z import buscar_todas, funcao_z


def z_ingenua(texto: str) -> list[int]:
    valores = []
    for i in range(len(texto)):
        tamanho = 0
        while i + tamanho < len(texto) and texto[tamanho] == texto[i + tamanho]:
            tamanho += 1
        valores.append(tamanho)
    return valores


class TestFuncaoZ(unittest.TestCase):
    def test_texto_vazio(self):
        self.assertEqual(funcao_z(""), [])

    def test_um_caractere(self):
        self.assertEqual(funcao_z("a"), [1])

    def test_sem_repeticao(self):
        self.assertEqual(funcao_z("abcd"), [4, 0, 0, 0])

    def test_prefixos_sobrepostos(self):
        self.assertEqual(funcao_z("abababa"), [7, 0, 5, 0, 3, 0, 1])

    def test_igual_a_versao_ingenua(self):
        gerador = random.Random(42)
        for _ in range(500):
            texto = "".join(gerador.choices("ab", k=gerador.randint(0, 40)))
            with self.subTest(texto=texto):
                self.assertEqual(funcao_z(texto), z_ingenua(texto))


class TestBuscarTodas(unittest.TestCase):
    def test_inicio_meio_e_fim(self):
        self.assertEqual(buscar_todas("sol e sol e sol", "sol"), [0, 6, 12])

    def test_ocorrencias_sobrepostas(self):
        self.assertEqual(buscar_todas("aaaa", "aa"), [0, 1, 2])

    def test_padrao_ausente(self):
        self.assertEqual(buscar_todas("algoritmo", "xyz"), [])

    def test_padrao_maior_que_o_texto(self):
        self.assertEqual(buscar_todas("aa", "aaa"), [])

    def test_texto_vazio(self):
        self.assertEqual(buscar_todas("", "a"), [])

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
