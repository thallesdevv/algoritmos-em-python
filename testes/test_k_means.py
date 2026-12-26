import unittest

from algoritmos.k_means import grupo_mais_proximo, inercia, k_means


class TestKMeans(unittest.TestCase):
    def test_separa_grupos_distantes(self):
        pontos = [(0, 0), (1, 0), (0, 1), (50, 50), (51, 50), (50, 51)]
        for semente in range(10):
            with self.subTest(semente=semente):
                grupos, _ = k_means(pontos, 2, semente=semente)
                self.assertEqual(len(set(grupos[:3])), 1)
                self.assertEqual(len(set(grupos[3:])), 1)
                self.assertNotEqual(grupos[0], grupos[3])

    def test_um_grupo_tem_centroide_na_media(self):
        grupos, centroides = k_means([(0, 0), (4, 0), (2, 6)], 1)
        self.assertEqual(grupos, [0, 0, 0])
        self.assertEqual(centroides, [(2.0, 2.0)])

    def test_um_unico_ponto(self):
        self.assertEqual(k_means([(7, -3)], 1), ([0], [(7.0, -3.0)]))

    def test_k_igual_ao_numero_de_pontos(self):
        pontos = [(1,), (5,), (9,)]
        grupos, centroides = k_means(pontos, 3)
        self.assertEqual(sorted(grupos), [0, 1, 2])
        self.assertEqual(inercia(pontos, grupos, centroides), 0)

    def test_coordenadas_negativas(self):
        _, centroides = k_means([(-10,), (-12,), (10,), (12,)], 2)
        self.assertEqual(sorted(centroides), [(-11.0,), (11.0,)])

    def test_pontos_duplicados(self):
        grupos, centroides = k_means([(1, 1), (1, 1), (8, 8), (8, 8)], 2)
        self.assertEqual(sorted(centroides), [(1.0, 1.0), (8.0, 8.0)])
        self.assertEqual(grupos[0], grupos[1])
        self.assertEqual(grupos[2], grupos[3])

    def test_mesma_semente_mesmo_resultado(self):
        pontos = [(x * 7 % 13, x * 5 % 11) for x in range(30)]
        self.assertEqual(k_means(pontos, 4, semente=3), k_means(pontos, 4, semente=3))

    def test_resultado_e_estavel(self):
        pontos = [(x * 7 % 13, x * 5 % 11) for x in range(30)]
        grupos, centroides = k_means(pontos, 3)
        for indice, centroide in enumerate(centroides):
            membros = [p for p, grupo in zip(pontos, grupos) if grupo == indice]
            self.assertTrue(membros)
            for eixo in range(2):
                media = sum(p[eixo] for p in membros) / len(membros)
                self.assertAlmostEqual(centroide[eixo], media)
        self.assertEqual(grupos, [grupo_mais_proximo(p, centroides) for p in pontos])

    def test_mais_iteracoes_nao_aumentam_a_inercia(self):
        pontos = [(x * 7 % 13, x * 5 % 11) for x in range(30)]
        valores = [
            inercia(pontos, *k_means(pontos, 4, max_iteracoes=limite))
            for limite in range(1, 8)
        ]
        for anterior, atual in zip(valores, valores[1:]):
            self.assertLessEqual(atual, anterior + 1e-9)

    def test_nao_altera_a_entrada(self):
        pontos = [[0, 0], [9, 9]]
        k_means(pontos, 2)
        self.assertEqual(pontos, [[0, 0], [9, 9]])

    def test_classifica_ponto_novo(self):
        _, centroides = k_means([(0,), (2,), (20,), (22,)], 2)
        self.assertEqual(centroides[grupo_mais_proximo((18,), centroides)], (21.0,))

    def test_pontos_invalidos(self):
        for pontos in ([], [()], [(1, 2), (3,)], [(float("nan"),)], [(float("inf"),)]):
            with self.subTest(pontos=pontos), self.assertRaises(ValueError):
                k_means(pontos, 1)

    def test_parametros_invalidos(self):
        pontos = [(1,), (1,), (2,)]
        for k in (0, -1, 3, 4):
            with self.subTest(k=k), self.assertRaises(ValueError):
                k_means(pontos, k)
        with self.assertRaises(ValueError):
            k_means(pontos, 1, max_iteracoes=0)

    def test_funcoes_auxiliares_recusam_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            grupo_mais_proximo((1,), [])
        with self.assertRaises(ValueError):
            grupo_mais_proximo((1,), [(1, 2)])
        with self.assertRaises(ValueError):
            inercia([(1,)], [], [(1,)])


if __name__ == "__main__":
    unittest.main()
