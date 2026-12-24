import unittest
from itertools import combinations

from algoritmos.subconjuntos import (
    gerar_subconjuntos,
    gerar_subconjuntos_bits,
    gerar_subconjuntos_de_tamanho,
    gerar_subconjuntos_unicos,
)


class TestGerarSubconjuntos(unittest.TestCase):
    geradores = (
        gerar_subconjuntos,
        gerar_subconjuntos_bits,
        gerar_subconjuntos_unicos,
    )

    def test_entrada_vazia(self):
        for gerar in self.geradores:
            with self.subTest(gerar=gerar.__name__):
                self.assertEqual(list(gerar([])), [[]])

    def test_um_elemento(self):
        for gerar in self.geradores:
            with self.subTest(gerar=gerar.__name__):
                self.assertEqual(list(gerar([7])), [[], [7]])

    def test_compara_com_itertools(self):
        itens = [-2, 0, 3, 5, 8]
        esperado = sorted(
            list(c) for k in range(len(itens) + 1) for c in combinations(itens, k)
        )
        for gerar in self.geradores:
            with self.subTest(gerar=gerar.__name__):
                self.assertEqual(sorted(gerar(itens)), esperado)

    def test_duplicados_tratados_como_distintos(self):
        self.assertEqual(list(gerar_subconjuntos([1, 1])), [[], [1], [1, 1], [1]])
        self.assertEqual(
            list(gerar_subconjuntos_bits([1, 1])), [[], [1], [1], [1, 1]]
        )

    def test_nao_altera_entrada_nem_compartilha_resultados(self):
        for gerar in self.geradores:
            with self.subTest(gerar=gerar.__name__):
                itens = [3, 1, 3]
                esperado = list(gerar(itens))
                obtido = []
                for subconjunto in gerar(itens):
                    obtido.append(subconjunto.copy())
                    subconjunto.append(99)
                self.assertEqual(obtido, esperado)
                self.assertEqual(itens, [3, 1, 3])


class TestGerarSubconjuntosUnicos(unittest.TestCase):
    def test_todos_iguais(self):
        self.assertEqual(
            list(gerar_subconjuntos_unicos([4, 4, 4])),
            [[], [4], [4, 4], [4, 4, 4]],
        )

    def test_duplicados_fora_de_ordem(self):
        itens = [2, 1, 2, 3, 1]
        obtido = [tuple(sorted(s)) for s in gerar_subconjuntos_unicos(itens)]
        esperado = {
            c for k in range(len(itens) + 1) for c in combinations(sorted(itens), k)
        }
        self.assertEqual(len(obtido), len(esperado))
        self.assertEqual(set(obtido), esperado)

    def test_itens_nao_hasheaveis(self):
        self.assertEqual(
            list(gerar_subconjuntos_unicos([[1], [1]])), [[], [[1]], [[1], [1]]]
        )


class TestGerarSubconjuntosDeTamanho(unittest.TestCase):
    def test_compara_com_itertools(self):
        for tamanho in range(7):
            with self.subTest(tamanho=tamanho):
                self.assertEqual(
                    list(gerar_subconjuntos_de_tamanho("abcde", tamanho)),
                    [list(c) for c in combinations("abcde", tamanho)],
                )

    def test_tamanho_zero(self):
        self.assertEqual(list(gerar_subconjuntos_de_tamanho([], 0)), [[]])

    def test_tamanho_negativo(self):
        with self.assertRaises(ValueError):
            list(gerar_subconjuntos_de_tamanho([1, 2], -1))


if __name__ == "__main__":
    unittest.main()
