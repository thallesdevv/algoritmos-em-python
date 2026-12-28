import random
import unittest

from algoritmos.a_estrela import a_estrela, menor_caminho_na_grade
from algoritmos.dijkstra import dijkstra

GRAFO = {
    "a": {"b": 7, "c": 9, "f": 14},
    "b": {"c": 10, "d": 15},
    "c": {"d": 11, "f": 2},
    "d": {"e": 6},
    "e": {},
    "f": {"e": 9},
}


def zero(vertice):
    return 0


class TestAEstrela(unittest.TestCase):
    def test_caminho_mais_barato(self):
        estimativas = {"a": 18, "b": 15, "c": 10, "d": 6, "e": 0, "f": 9}
        esperado = (20, ["a", "c", "f", "e"])
        self.assertEqual(a_estrela(GRAFO, "a", "e", estimativas.get), esperado)
        self.assertEqual(a_estrela(GRAFO, "a", "e", zero), esperado)

    def test_origem_igual_ao_destino(self):
        self.assertEqual(a_estrela({1: {}}, 1, 1, zero), (0, [1]))

    def test_destino_inalcancavel(self):
        self.assertIsNone(a_estrela({1: {2: 3}}, 2, 1, zero))

    def test_ciclo_laco_e_peso_zero(self):
        grafo = {1: {1: 3, 2: 0}, 2: {1: 0, 3: 2}, 3: {1: 1}}
        self.assertEqual(a_estrela(grafo, 1, 3, zero), (2, [1, 2, 3]))

    def test_empate_entre_vertices_nao_comparaveis(self):
        grafo = {"a": {1: 2, "b": 2, None: 2}, None: {"fim": 1}}
        self.assertEqual(a_estrela(grafo, "a", "fim", zero), (3, ["a", None, "fim"]))

    def test_heuristica_admissivel_mas_inconsistente(self):
        # "c" é expandido primeiro pelo caminho caro e precisa ser reaberto.
        grafo = {"a": {"b": 1, "c": 3}, "b": {"c": 1}, "c": {"d": 3}}
        estimativas = {"a": 0, "b": 4, "c": 0, "d": 0}
        self.assertEqual(
            a_estrela(grafo, "a", "d", estimativas.get), (5, ["a", "b", "c", "d"])
        )

    def test_heuristica_evita_explorar_o_lado_errado(self):
        grafo = {i: {i - 1: 1, i + 1: 1} for i in range(-50, 51)}
        visitados = set()

        def heuristica(vertice):
            visitados.add(vertice)
            return abs(10 - vertice)

        custo, _ = a_estrela(grafo, 0, 10, heuristica)
        self.assertEqual(custo, 10)
        self.assertEqual(visitados, set(range(-1, 11)))

    def test_mesmo_custo_que_dijkstra_em_grafos_aleatorios(self):
        gerador = random.Random(42)
        for _ in range(200):
            n = gerador.randint(1, 8)
            grafo = {
                u: {v: gerador.randint(0, 9) for v in range(n) if gerador.random() < 0.3}
                for u in range(n)
            }
            # Frações aleatórias do custo real: admissíveis, em geral inconsistentes.
            estimativas = {
                u: dijkstra(grafo, u).get(n - 1, 0) * gerador.random()
                for u in range(n)
            }
            resultado = a_estrela(grafo, 0, n - 1, estimativas.get)
            esperado = dijkstra(grafo, 0).get(n - 1)
            with self.subTest(grafo=grafo):
                if esperado is None:
                    self.assertIsNone(resultado)
                    continue
                custo, caminho = resultado
                self.assertEqual(custo, esperado)
                self.assertEqual((caminho[0], caminho[-1]), (0, n - 1))
                self.assertEqual(
                    sum(grafo[u][v] for u, v in zip(caminho, caminho[1:])), custo
                )

    def test_entradas_invalidas(self):
        for grafo, origem, destino in (
            ({}, 1, 1),
            ({1: {}}, 1, 9),
            ({1: {}}, 9, 1),
            ({1: {2: -3}}, 1, 2),
            ({1: {2: float("nan")}}, 1, 2),
        ):
            with self.subTest(grafo=grafo), self.assertRaises(ValueError):
                a_estrela(grafo, origem, destino, zero)

    def test_estimativa_invalida(self):
        for valor in (-1, float("nan")):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                a_estrela({1: {2: 1}}, 1, 2, lambda vertice: valor)


class TestMenorCaminhoNaGrade(unittest.TestCase):
    def test_contorna_paredes(self):
        grade = ["..#.", ".##.", "...."]
        caminho = menor_caminho_na_grade(grade, (0, 1), (0, 3))
        self.assertEqual(
            caminho,
            [(0, 1), (0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (2, 3), (1, 3), (0, 3)],
        )

    def test_uma_celula(self):
        self.assertEqual(menor_caminho_na_grade(["."], (0, 0), (0, 0)), [(0, 0)])

    def test_sem_passagem(self):
        self.assertIsNone(menor_caminho_na_grade([".#.", ".#."], (0, 0), (1, 2)))

    def test_posicoes_invalidas(self):
        for grade, inicio, fim in (
            ([], (0, 0), (0, 0)),
            ([".#"], (0, 0), (0, 1)),
            ([".."], (0, 0), (0, 5)),
            ([".."], (-1, 0), (0, 1)),
        ):
            with self.subTest(grade=grade, fim=fim), self.assertRaises(ValueError):
                menor_caminho_na_grade(grade, inicio, fim)


if __name__ == "__main__":
    unittest.main()
