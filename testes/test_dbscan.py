import math
import unittest

from algoritmos.dbscan import RUIDO, dbscan, vizinhos


class TestDbscan(unittest.TestCase):
    def test_separa_grupos_e_ruido(self):
        pontos = [(0, 0), (50, 50), (0, 1), (51, 50), (1, 0), (50, 51), (20, 20)]
        self.assertEqual(dbscan(pontos, 1.5, 3), [0, 1, 0, 1, 0, 1, RUIDO])

    def test_sem_pontos(self):
        self.assertEqual(dbscan([], 1, 2), [])

    def test_um_ponto(self):
        self.assertEqual(dbscan([(3, 4)], 1, 2), [RUIDO])
        self.assertEqual(dbscan([(3, 4)], 1, 1), [0])

    def test_pontos_repetidos_contam_como_vizinhos(self):
        self.assertEqual(dbscan([(2, 2)] * 4, 0.1, 4), [0, 0, 0, 0])
        self.assertEqual(dbscan([(2, 2)] * 4, 0.1, 5), [RUIDO] * 4)

    def test_distancia_igual_ao_raio_e_coordenadas_negativas(self):
        self.assertEqual(dbscan([(-5,), (-3,), (-1,), (2,)], 2, 2), [0, 0, 0, RUIDO])

    def test_borda_visitada_antes_do_nucleo_deixa_de_ser_ruido(self):
        # Só o ponto 1 é núcleo; o 0 é visitado primeiro e parece ruído.
        self.assertEqual(dbscan([(0,), (1,), (2,)], 1, 3), [0, 0, 0])

    def test_borda_nao_expande_o_grupo(self):
        # Só o ponto 1 é núcleo; o 3 está ao alcance apenas do 2, que é borda.
        pontos = [(0,), (0.5,), (1,), (2,), (3,)]
        self.assertEqual(dbscan(pontos, 1, 4), [0, 0, 0, 0, RUIDO])

    def test_borda_disputada_fica_com_o_primeiro_grupo(self):
        esquerda = [(-2,), (-1.5,), (-1,)]
        direita = [(1,), (1.5,), (2,)]
        self.assertEqual(
            dbscan(esquerda + [(0,)] + direita, 1, 4), [0, 0, 0, 0, 1, 1, 1]
        )
        self.assertEqual(
            dbscan(direita + [(0,)] + esquerda, 1, 4), [0, 0, 0, 0, 1, 1, 1]
        )

    def test_aneis_concentricos(self):
        def anel(raio, quantidade):
            passo = 2 * math.pi / quantidade
            return [
                (raio * math.cos(i * passo), raio * math.sin(i * passo))
                for i in range(quantidade)
            ]

        grupos = dbscan(anel(1, 20) + anel(5, 80), 0.5, 3)
        self.assertEqual(grupos, [0] * 20 + [1] * 80)

    def test_vizinhos_inclui_o_proprio_ponto(self):
        self.assertEqual(vizinhos([(0, 0), (3, 4), (6, 8)], 1, 5), [0, 1, 2])
        self.assertEqual(vizinhos([(0, 0), (3, 4), (6, 8)], 0, 4.9), [0])

    def test_entradas_invalidas(self):
        for raio in (0, -1, math.inf, math.nan):
            with self.subTest(raio=raio), self.assertRaises(ValueError):
                dbscan([(0, 0)], raio, 2)
        with self.assertRaises(ValueError):
            dbscan([(0, 0)], 1, 0)
        with self.assertRaises(ValueError):
            dbscan([(0, 0), (1,)], 1, 2)
        with self.assertRaises(ValueError):
            dbscan([(0, math.nan)], 1, 2)


if __name__ == "__main__":
    unittest.main()
