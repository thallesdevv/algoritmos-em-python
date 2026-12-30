import unittest

from algoritmos.passeio_do_cavalo import passeio_do_cavalo


class TestPasseioDoCavalo(unittest.TestCase):
    def verificar(self, linhas, colunas, inicio=(0, 0)):
        caminho = passeio_do_cavalo(linhas, colunas, inicio)
        self.assertIsNotNone(caminho)
        self.assertEqual(caminho[0], inicio)
        todas = {(linha, coluna) for linha in range(linhas) for coluna in range(colunas)}
        self.assertEqual(len(caminho), len(todas))
        self.assertEqual(set(caminho), todas)
        for (l1, c1), (l2, c2) in zip(caminho, caminho[1:]):
            self.assertEqual({abs(l1 - l2), abs(c1 - c2)}, {1, 2})

    def test_tabuleiro_padrao_de_todas_as_casas(self):
        for linha in range(8):
            for coluna in range(8):
                with self.subTest(inicio=(linha, coluna)):
                    self.verificar(8, 8, (linha, coluna))

    def test_tabuleiros_retangulares(self):
        for linhas, colunas in [(3, 4), (4, 3), (3, 7), (5, 6), (6, 9)]:
            with self.subTest(linhas=linhas, colunas=colunas):
                self.verificar(linhas, colunas)

    def test_tabuleiro_grande_nao_estoura_a_recursao(self):
        self.verificar(40, 40)

    def test_uma_unica_casa(self):
        self.assertEqual(passeio_do_cavalo(1, 1), [(0, 0)])

    def test_tabuleiros_sem_passeio(self):
        for linhas, colunas in [(1, 2), (2, 2), (2, 5), (3, 3), (3, 5), (3, 6), (4, 4)]:
            for linha in range(linhas):
                for coluna in range(colunas):
                    with self.subTest(tabuleiro=(linhas, colunas), inicio=(linha, coluna)):
                        self.assertIsNone(passeio_do_cavalo(linhas, colunas, (linha, coluna)))

    def test_tabuleiro_impar_depende_da_cor_inicial(self):
        for linha in range(5):
            for coluna in range(5):
                with self.subTest(inicio=(linha, coluna)):
                    if (linha + coluna) % 2 == 0:
                        self.verificar(5, 5, (linha, coluna))
                    else:
                        self.assertIsNone(passeio_do_cavalo(5, 5, (linha, coluna)))

    def test_quatro_linhas_exige_inicio_na_borda(self):
        for coluna in range(6):
            with self.subTest(coluna=coluna):
                self.verificar(4, 6, (0, coluna))
                self.verificar(6, 4, (coluna, 3))
                self.assertIsNone(passeio_do_cavalo(4, 6, (1, coluna)))
                self.assertIsNone(passeio_do_cavalo(6, 4, (coluna, 2)))

    def test_dimensoes_invalidas(self):
        for linhas, colunas in [(0, 5), (5, 0), (-1, 3)]:
            with self.subTest(linhas=linhas, colunas=colunas):
                with self.assertRaises(ValueError):
                    passeio_do_cavalo(linhas, colunas)

    def test_inicio_fora_do_tabuleiro(self):
        for inicio in [(-1, 0), (0, 8), (8, 0)]:
            with self.subTest(inicio=inicio):
                with self.assertRaises(ValueError):
                    passeio_do_cavalo(8, 8, inicio)


if __name__ == "__main__":
    unittest.main()
