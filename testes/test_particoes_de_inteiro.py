import unittest

from algoritmos.particoes_de_inteiro import contar_particoes, gerar_particoes


class TestGerarParticoes(unittest.TestCase):
    def test_caso_comum(self):
        self.assertEqual(
            list(gerar_particoes(5)),
            [
                [5],
                [4, 1],
                [3, 2],
                [3, 1, 1],
                [2, 2, 1],
                [2, 1, 1, 1],
                [1, 1, 1, 1, 1],
            ],
        )

    def test_zero_tem_apenas_a_particao_vazia(self):
        self.assertEqual(list(gerar_particoes(0)), [[]])

    def test_um(self):
        self.assertEqual(list(gerar_particoes(1)), [[1]])

    def test_particoes_validas_e_sem_repeticao(self):
        for n in range(1, 16):
            with self.subTest(n=n):
                particoes = list(gerar_particoes(n))
                for particao in particoes:
                    self.assertEqual(sum(particao), n)
                    self.assertGreater(min(particao), 0)
                    self.assertEqual(particao, sorted(particao, reverse=True))
                self.assertEqual(len(set(map(tuple, particoes))), len(particoes))

    def test_alterar_resultado_nao_afeta_o_gerador(self):
        gerador = gerar_particoes(3)
        next(gerador).clear()
        self.assertEqual(list(gerador), [[2, 1], [1, 1, 1]])

    def test_entrada_invalida_falha_na_chamada(self):
        for invalido in (-1, 2.0, "3", True):
            with self.subTest(n=invalido), self.assertRaises(ValueError):
                gerar_particoes(invalido)


class TestContarParticoes(unittest.TestCase):
    def test_primeiros_valores(self):
        esperados = [1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42]
        self.assertEqual([contar_particoes(n) for n in range(11)], esperados)

    def test_valor_grande(self):
        self.assertEqual(contar_particoes(200), 3972999029388)

    def test_contagem_coincide_com_a_listagem(self):
        for n in range(21):
            with self.subTest(n=n):
                self.assertEqual(
                    contar_particoes(n), sum(1 for _ in gerar_particoes(n))
                )

    def test_entrada_invalida(self):
        for invalido in (-5, 1.5, None, False):
            with self.subTest(n=invalido), self.assertRaises(ValueError):
                contar_particoes(invalido)


if __name__ == "__main__":
    unittest.main()
