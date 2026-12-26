import math
import random
import unittest

from algoritmos.arvore_de_decisao import (
    Divisao,
    Folha,
    indice_gini,
    prever,
    treinar,
)


class TestArvoreDeDecisao(unittest.TestCase):
    def test_indice_gini(self):
        self.assertEqual(indice_gini({"a": 5}), 0)
        self.assertAlmostEqual(indice_gini({"a": 1, "b": 3}), 0.375)
        self.assertAlmostEqual(indice_gini({"a": 1, "b": 1, "c": 1}), 2 / 3)

    def test_gini_sem_elementos(self):
        with self.assertRaises(ValueError):
            indice_gini({})

    def test_um_ponto(self):
        self.assertEqual(treinar([[3]], ["a"]), Folha("a"))

    def test_classe_unica_vira_folha(self):
        self.assertEqual(treinar([[1], [2], [3]], ["a"] * 3), Folha("a"))

    def test_escolhe_o_atributo_que_separa(self):
        pontos = [[5, 1], [1, 2], [4, 8], [2, 9]]
        arvore = treinar(pontos, ["a", "a", "b", "b"])
        self.assertEqual(arvore, Divisao(1, 5.0, Folha("a"), Folha("b")))

    def test_valores_negativos(self):
        arvore = treinar([[-9], [-7], [-3], [-1]], ["a", "a", "b", "b"])
        self.assertEqual(arvore.limiar, -5)
        self.assertEqual(prever(arvore, [-5]), "a")
        self.assertEqual(prever(arvore, [-4.9]), "b")

    def test_tres_classes(self):
        pontos = [[1], [2], [5], [6], [9], [10]]
        rotulos = ["a", "a", "b", "b", "c", "c"]
        arvore = treinar(pontos, rotulos)
        self.assertEqual([prever(arvore, p) for p in pontos], rotulos)

    def test_xor(self):
        pontos = [[0, 0], [0, 1], [1, 0], [1, 1]]
        rotulos = ["nao", "sim", "sim", "nao"]
        arvore = treinar(pontos, rotulos)
        self.assertEqual([prever(arvore, p) for p in pontos], rotulos)

    def test_pontos_duplicados_com_rotulos_diferentes(self):
        self.assertEqual(treinar([[1]] * 3, ["a", "b", "b"]), Folha("b"))
        self.assertEqual(treinar([[1]] * 2, ["b", "a"]), Folha("b"))

    def test_profundidade_maxima(self):
        pontos = [[1], [2], [3], [4], [5]]
        rotulos = ["a", "b", "a", "b", "a"]
        self.assertEqual(treinar(pontos, rotulos, 0), Folha("a"))
        arvore = treinar(pontos, rotulos, 1)
        self.assertIsInstance(arvore.esquerda, Folha)
        self.assertIsInstance(arvore.direita, Folha)

    def test_valores_vizinhos_em_ponto_flutuante(self):
        maior = math.nextafter(1.0, 2.0)
        for a, b in ((1.0, maior), (maior, math.nextafter(maior, 2.0))):
            arvore = treinar([[a], [b]], ["a", "b"])
            self.assertEqual(prever(arvore, [a]), "a")
            self.assertEqual(prever(arvore, [b]), "b")

    def test_acerta_todo_o_treino_sem_limite_de_profundidade(self):
        gerador = random.Random(42)
        pontos = [[gerador.random(), gerador.random()] for _ in range(80)]
        rotulos = [gerador.choice("abc") for _ in pontos]
        arvore = treinar(pontos, rotulos, profundidade_maxima=80)
        self.assertEqual([prever(arvore, p) for p in pontos], rotulos)

    def test_treino_invalido(self):
        casos = [
            ([], [], 1),
            ([[1]], ["a", "b"], 1),
            ([[]], ["a"], 1),
            ([[1], [1, 2]], ["a", "b"], 1),
            ([[math.nan]], ["a"], 1),
            ([[math.inf]], ["a"], 1),
            ([[1]], ["a"], -1),
        ]
        for pontos, rotulos, profundidade in casos:
            with self.subTest(pontos=pontos, rotulos=rotulos):
                with self.assertRaises(ValueError):
                    treinar(pontos, rotulos, profundidade)

    def test_previsao_com_atributos_a_menos(self):
        arvore = treinar([[0, 1], [0, 2]], ["a", "b"])
        with self.assertRaises(ValueError):
            prever(arvore, [0])


if __name__ == "__main__":
    unittest.main()
