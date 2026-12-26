import math
import unittest

from algoritmos.naive_bayes import calcular_probabilidades, prever, treinar

DOCUMENTOS = [
    ["ganhe", "dinheiro"],
    ["dinheiro", "facil"],
    ["reuniao", "amanha"],
    ["relatorio", "da", "reuniao"],
]
ROTULOS = ["spam", "spam", "normal", "normal"]


class TestNaiveBayes(unittest.TestCase):
    def setUp(self):
        self.modelo = treinar(DOCUMENTOS, ROTULOS)

    def test_classifica_documentos_novos(self):
        self.assertEqual(prever(self.modelo, ["dinheiro", "amanha", "facil"]), "spam")
        self.assertEqual(prever(self.modelo, ["relatorio", "amanha"]), "normal")

    def test_probabilidade_calculada_a_mao(self):
        # P(dinheiro | spam) = 3/11 e P(dinheiro | normal) = 1/12.
        probabilidades = calcular_probabilidades(self.modelo, ["dinheiro"])
        self.assertAlmostEqual(probabilidades["spam"], 36 / 47)
        self.assertAlmostEqual(probabilidades["normal"], 11 / 47)

    def test_palavras_de_cada_classe_somam_um(self):
        for logs in self.modelo.log_palavras.values():
            self.assertAlmostEqual(sum(math.exp(log) for log in logs.values()), 1)

    def test_palavras_repetidas_reforcam_a_classe(self):
        uma = calcular_probabilidades(self.modelo, ["dinheiro"])
        duas = calcular_probabilidades(self.modelo, ["dinheiro", "dinheiro"])
        self.assertGreater(duas["spam"], uma["spam"])

    def test_documento_vazio_ou_desconhecido_usa_frequencia_das_classes(self):
        modelo = treinar([["a"], ["b"], ["b"], ["b"]], ["x", "y", "y", "y"])
        for documento in ([], ["desconhecida"]):
            probabilidades = calcular_probabilidades(modelo, documento)
            self.assertAlmostEqual(probabilidades["x"], 0.25)
            self.assertAlmostEqual(probabilidades["y"], 0.75)

    def test_empate_fica_com_a_primeira_classe(self):
        self.assertEqual(prever(self.modelo, []), "spam")

    def test_uma_unica_classe(self):
        modelo = treinar([["a"]], ["unica"])
        self.assertEqual(calcular_probabilidades(modelo, ["a"]), {"unica": 1.0})

    def test_tres_classes(self):
        modelo = treinar([["gol"], ["voto"], ["filme"]], ["esporte", "politica", "arte"])
        self.assertEqual(prever(modelo, ["voto"]), "politica")
        self.assertEqual(prever(modelo, ["filme"]), "arte")

    def test_documento_longo_nao_perde_precisao(self):
        probabilidades = calcular_probabilidades(self.modelo, ["reuniao"] * 5000)
        self.assertAlmostEqual(probabilidades["normal"], 1)
        self.assertAlmostEqual(sum(probabilidades.values()), 1)

    def test_alfa_menor_confia_mais_nas_contagens(self):
        pouco_suave = treinar(DOCUMENTOS, ROTULOS, alfa=0.01)
        self.assertGreater(
            calcular_probabilidades(pouco_suave, ["dinheiro"])["spam"],
            calcular_probabilidades(self.modelo, ["dinheiro"])["spam"],
        )

    def test_treino_invalido(self):
        for documentos, rotulos in (
            ([], []),
            ([["a"]], ["x", "y"]),
            ([[], []], ["x", "y"]),
            (["texto puro"], ["x"]),
        ):
            with self.subTest(documentos=documentos), self.assertRaises(ValueError):
                treinar(documentos, rotulos)

    def test_alfa_invalido(self):
        for alfa in (0, -1, math.inf, math.nan):
            with self.subTest(alfa=alfa), self.assertRaises(ValueError):
                treinar(DOCUMENTOS, ROTULOS, alfa=alfa)

    def test_previsao_recusa_texto_puro(self):
        with self.assertRaises(ValueError):
            prever(self.modelo, "ganhe dinheiro")


if __name__ == "__main__":
    unittest.main()
