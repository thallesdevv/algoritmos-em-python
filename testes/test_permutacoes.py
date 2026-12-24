import itertools
import unittest

from algoritmos.permutacoes import (
    gerar_permutacoes,
    gerar_permutacoes_unicas,
    proxima_permutacao,
)


class TestPermutacoes(unittest.TestCase):
    def test_vazio(self):
        self.assertEqual(list(gerar_permutacoes([])), [[]])
        self.assertEqual(list(gerar_permutacoes_unicas([])), [[]])

    def test_um_elemento(self):
        self.assertEqual(list(gerar_permutacoes([7])), [[7]])
        self.assertEqual(list(gerar_permutacoes_unicas([7])), [[7]])

    def test_igual_a_itertools(self):
        for itens in ([1, 2], [-3, 0, 5], "abcd", [4, 1, 3, 2, 5], [1, 1, 2]):
            with self.subTest(itens=itens):
                esperado = [list(p) for p in itertools.permutations(itens)]
                self.assertEqual(list(gerar_permutacoes(itens)), esperado)

    def test_unicas_com_duplicados(self):
        for itens in ([1, 1, 2, 2], [2, 1, 2], "arara", [0, 0, 0]):
            with self.subTest(itens=itens):
                obtido = [tuple(p) for p in gerar_permutacoes_unicas(itens)]
                self.assertEqual(len(obtido), len(set(obtido)))
                self.assertEqual(set(obtido), set(itertools.permutations(itens)))

    def test_unicas_com_itens_nao_hasheaveis(self):
        self.assertEqual(
            list(gerar_permutacoes_unicas([[1], [1], [2]])),
            [[[1], [1], [2]], [[1], [2], [1]], [[2], [1], [1]]],
        )

    def test_nao_altera_a_entrada(self):
        itens = [1, 2, 3]
        list(gerar_permutacoes(itens))
        list(gerar_permutacoes_unicas(itens))
        proxima_permutacao(itens)
        self.assertEqual(itens, [1, 2, 3])

    def test_resultados_independentes(self):
        gerador = gerar_permutacoes([1, 2, 3])
        next(gerador).clear()
        self.assertEqual(next(gerador), [1, 3, 2])

    def test_proxima_percorre_todas_em_ordem(self):
        for itens in ([1, 2, 3, 4], [-1, 0, 0, 2]):
            with self.subTest(itens=itens):
                obtido = []
                atual = itens
                while atual is not None:
                    obtido.append(tuple(atual))
                    atual = proxima_permutacao(atual)
                self.assertEqual(obtido, sorted(set(itertools.permutations(itens))))

    def test_proxima_inexistente(self):
        for itens in ([], [1], [2, 2], [3, 2, 1]):
            with self.subTest(itens=itens):
                self.assertIsNone(proxima_permutacao(itens))


if __name__ == "__main__":
    unittest.main()
