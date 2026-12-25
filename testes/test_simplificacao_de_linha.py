import unittest

from algoritmos.simplificacao_de_linha import (
    distancia_ao_segmento,
    simplificacao_de_linha,
)


class TestSimplificacaoDeLinha(unittest.TestCase):
    def test_remove_pequenas_oscilacoes(self):
        pontos = [(0, 0), (1, 0.1), (2, -0.1), (3, 0.1), (4, 0)]
        self.assertEqual(simplificacao_de_linha(pontos, 0.5), [(0, 0), (4, 0)])

    def test_mantem_pico(self):
        pontos = [(0, 0), (1, 0), (2, 5), (3, 0), (4, 0)]
        self.assertEqual(simplificacao_de_linha(pontos, 1), [(0, 0), (2, 5), (4, 0)])

    def test_linha_vazia_um_e_dois_pontos(self):
        for pontos in ([], [(1, 2)], [(1, 2), (3, 4)]):
            with self.subTest(pontos=pontos):
                self.assertEqual(simplificacao_de_linha(pontos, 10), pontos)

    def test_tolerancia_zero_remove_so_colineares(self):
        pontos = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
        self.assertEqual(simplificacao_de_linha(pontos, 0), [(0, 0), (2, 0), (2, 2)])

    def test_distancia_igual_a_tolerancia_descarta(self):
        self.assertEqual(
            simplificacao_de_linha([(0, 0), (1, 1), (2, 0)], 1), [(0, 0), (2, 0)]
        )

    def test_coordenadas_negativas(self):
        pontos = [(-4, -4), (-3, -3.1), (-2, -2), (-1, -6)]
        self.assertEqual(
            simplificacao_de_linha(pontos, 0.5), [(-4, -4), (-2, -2), (-1, -6)]
        )

    def test_linha_fechada(self):
        quadrado = [(0, 0), (2, 0), (4, 0), (4, 4), (0, 4), (0, 0)]
        self.assertEqual(
            simplificacao_de_linha(quadrado, 0.1),
            [(0, 0), (4, 0), (4, 4), (0, 4), (0, 0)],
        )

    def test_pontos_duplicados(self):
        self.assertEqual(
            simplificacao_de_linha([(1, 1)] * 4, 0), [(1, 1), (1, 1)]
        )

    def test_ponto_alem_da_extremidade_e_mantido(self):
        self.assertEqual(
            simplificacao_de_linha([(0, 0), (10, 0), (4, 0)], 1),
            [(0, 0), (10, 0), (4, 0)],
        )

    def test_descartados_respeitam_a_tolerancia(self):
        pontos = [(x, (x * 7) % 5) for x in range(40)]
        tolerancia = 1.5
        resultado = simplificacao_de_linha(pontos, tolerancia)
        self.assertLess(len(resultado), len(pontos))
        for ponto in pontos:
            menor = min(
                distancia_ao_segmento(ponto, a, b)
                for a, b in zip(resultado, resultado[1:])
            )
            self.assertLessEqual(menor, tolerancia)

    def test_nao_altera_a_entrada(self):
        pontos = [(0, 0), (1, 0), (2, 0)]
        simplificacao_de_linha(pontos, 1)
        self.assertEqual(pontos, [(0, 0), (1, 0), (2, 0)])

    def test_tolerancia_invalida(self):
        for tolerancia in (-1, float("nan"), float("inf")):
            with self.subTest(tolerancia=tolerancia):
                with self.assertRaises(ValueError):
                    simplificacao_de_linha([(0, 0), (1, 1)], tolerancia)


if __name__ == "__main__":
    unittest.main()
