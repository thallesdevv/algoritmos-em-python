import random
import unittest

from algoritmos.justificacao_de_texto import (
    justificar,
    preencher_linha,
    quebrar_linhas,
)


def custo_das_linhas(linhas, largura):
    return sum((largura - len(" ".join(linha))) ** 2 for linha in linhas[:-1])


def menor_custo_por_forca_bruta(palavras, largura):
    """Testa todas as combinações de quebras possíveis."""
    custos = []
    for mascara in range(2 ** (len(palavras) - 1)):
        linhas = [[palavras[0]]]
        for indice, palavra in enumerate(palavras[1:]):
            if mascara >> indice & 1:
                linhas.append([palavra])
            else:
                linhas[-1].append(palavra)
        if all(len(" ".join(linha)) <= largura for linha in linhas):
            custos.append(custo_das_linhas(linhas, largura))
    return min(custos)


class TestJustificacaoDeTexto(unittest.TestCase):
    def test_texto_comum(self):
        self.assertEqual(
            justificar("o rato roeu a roupa do rei", 11),
            ["o rato roeu", "a  roupa do", "rei        "],
        )

    def test_texto_vazio_ou_so_com_espacos(self):
        self.assertEqual(justificar("", 5), [])
        self.assertEqual(justificar(" \n\t ", 5), [])

    def test_uma_palavra(self):
        self.assertEqual(justificar("sol", 5), ["sol  "])
        self.assertEqual(justificar("praia", 5), ["praia"])

    def test_ultima_linha_fica_a_esquerda(self):
        self.assertEqual(justificar("a b", 10), ["a b       "])

    def test_ignora_espacos_repetidos_e_quebras(self):
        self.assertEqual(
            justificar("  o  rato\nroeu a\troupa ", 11),
            justificar("o rato roeu a roupa", 11),
        )

    def test_espacos_extras_ficam_a_esquerda(self):
        self.assertEqual(preencher_linha(["a", "b", "c", "d"], 12), "a   b   c  d")

    def test_quebra_melhor_que_a_gulosa(self):
        # O método guloso daria "aaa bb", "cc", "ddddd", de custo 16.
        linhas = quebrar_linhas(["aaa", "bb", "cc", "ddddd"], 6)
        self.assertEqual(linhas, [["aaa"], ["bb", "cc"], ["ddddd"]])
        self.assertEqual(custo_das_linhas(linhas, 6), 10)

    def test_custo_minimo_igual_ao_da_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(100):
            palavras = [
                "x" * gerador.randint(1, 6) for _ in range(gerador.randint(1, 9))
            ]
            largura = gerador.randint(6, 15)
            linhas = quebrar_linhas(palavras, largura)
            self.assertEqual(
                custo_das_linhas(linhas, largura),
                menor_custo_por_forca_bruta(palavras, largura),
            )

    def test_mantem_palavras_e_largura(self):
        texto = "a justificação alinha o parágrafo nas duas margens da página"
        for largura in range(12, 70):
            linhas = justificar(texto, largura)
            self.assertTrue(all(len(linha) == largura for linha in linhas))
            self.assertEqual(" ".join(linhas).split(), texto.split())

    def test_palavra_maior_que_a_largura(self):
        with self.assertRaises(ValueError):
            justificar("um paralelepípedo", 8)
        with self.assertRaises(ValueError):
            preencher_linha(["ab", "cd"], 4)

    def test_largura_invalida(self):
        for largura in (0, -3):
            with self.assertRaises(ValueError):
                justificar("texto", largura)


if __name__ == "__main__":
    unittest.main()
