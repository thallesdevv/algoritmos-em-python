import random
import unittest

from algoritmos.vetor_de_sufixos import (
    buscar_padrao,
    maior_substring_repetida,
    vetor_de_prefixos_comuns,
    vetor_de_sufixos,
)


def sufixos_por_forca_bruta(texto: str) -> list[int]:
    return sorted(range(len(texto)), key=lambda inicio: texto[inicio:])


class TestVetorDeSufixos(unittest.TestCase):
    def test_exemplo_classico(self):
        self.assertEqual(vetor_de_sufixos("banana"), [5, 3, 1, 0, 4, 2])

    def test_texto_vazio_e_um_caractere(self):
        self.assertEqual(vetor_de_sufixos(""), [])
        self.assertEqual(vetor_de_sufixos("x"), [0])

    def test_caracteres_todos_iguais(self):
        self.assertEqual(vetor_de_sufixos("a" * 50), list(range(49, -1, -1)))

    def test_acentos_e_emojis(self):
        texto = "ação 😀 é ação 😀 € z"
        self.assertEqual(vetor_de_sufixos(texto), sufixos_por_forca_bruta(texto))

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(300):
            texto = "".join(gerador.choices("abc", k=gerador.randint(0, 40)))
            with self.subTest(texto=texto):
                self.assertEqual(
                    vetor_de_sufixos(texto), sufixos_por_forca_bruta(texto)
                )


class TestVetorDePrefixosComuns(unittest.TestCase):
    def test_exemplo_classico(self):
        self.assertEqual(
            vetor_de_prefixos_comuns("banana", [5, 3, 1, 0, 4, 2]),
            [0, 1, 3, 0, 0, 2],
        )

    def test_texto_vazio(self):
        self.assertEqual(vetor_de_prefixos_comuns("", []), [])

    def test_vetor_invalido(self):
        for sufixos in ([0, 1], [0, 0, 1], [1, 2, 3]):
            with self.subTest(sufixos=sufixos):
                with self.assertRaises(ValueError):
                    vetor_de_prefixos_comuns("abc", sufixos)


class TestBuscarPadrao(unittest.TestCase):
    def test_ocorrencias_sobrepostas(self):
        self.assertEqual(buscar_padrao("aaaa", "aa", vetor_de_sufixos("aaaa")), [0, 1, 2])

    def test_padrao_ausente_ou_maior_que_o_texto(self):
        sufixos = vetor_de_sufixos("banana")
        self.assertEqual(buscar_padrao("banana", "x", sufixos), [])
        self.assertEqual(buscar_padrao("banana", "bananada", sufixos), [])
        self.assertEqual(buscar_padrao("", "a", []), [])

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(7)
        for _ in range(300):
            texto = "".join(gerador.choices("ab", k=gerador.randint(0, 30)))
            padrao = "".join(gerador.choices("ab", k=gerador.randint(1, 4)))
            esperado = [i for i in range(len(texto)) if texto.startswith(padrao, i)]
            with self.subTest(texto=texto, padrao=padrao):
                self.assertEqual(
                    buscar_padrao(texto, padrao, vetor_de_sufixos(texto)), esperado
                )

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            buscar_padrao("abc", "", vetor_de_sufixos("abc"))
        with self.assertRaises(ValueError):
            buscar_padrao("abc", "a", [0])


class TestMaiorSubstringRepetida(unittest.TestCase):
    def test_encontra_repeticao(self):
        self.assertEqual(maior_substring_repetida("banana"), "ana")
        self.assertEqual(maior_substring_repetida("o rato roeu o rato"), "o rato")

    def test_empate_usa_ordem_alfabetica(self):
        self.assertEqual(maior_substring_repetida("yxyx1ab2ab"), "ab")

    def test_sem_repeticao(self):
        self.assertEqual(maior_substring_repetida("abc"), "")
        self.assertEqual(maior_substring_repetida(""), "")


if __name__ == "__main__":
    unittest.main()
