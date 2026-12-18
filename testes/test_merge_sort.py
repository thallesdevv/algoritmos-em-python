import random
import unittest

from algoritmos.merge_sort import intercalar, merge_sort


class TestMergeSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(
            merge_sort([38, 27, 43, 3, 9, 82, 10]), [3, 9, 10, 27, 38, 43, 82]
        )

    def test_lista_vazia(self):
        self.assertEqual(merge_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(merge_sort([42]), [42])

    def test_duplicados(self):
        self.assertEqual(merge_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negativos(self):
        self.assertEqual(merge_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(merge_sort([1, 2, 3, 4]), [1, 2, 3, 4])
        self.assertEqual(merge_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_decrescente(self):
        self.assertEqual(merge_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1])

    def test_floats(self):
        self.assertEqual(merge_sort([2.5, -0.5, 1.0]), [-0.5, 1.0, 2.5])

    def test_strings(self):
        self.assertEqual(merge_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"])

    def test_estavel(self):
        class Item:
            def __init__(self, chave, rotulo):
                self.chave = chave
                self.rotulo = rotulo

            def __lt__(self, outro):
                return self.chave < outro.chave

        itens = [Item(2, "a"), Item(1, "b"), Item(2, "c"), Item(1, "d")]
        rotulos = [item.rotulo for item in merge_sort(itens)]
        self.assertEqual(rotulos, ["b", "d", "a", "c"])
        rotulos = [item.rotulo for item in merge_sort(itens, decrescente=True)]
        self.assertEqual(rotulos, ["a", "c", "b", "d"])

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        merge_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(merge_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(merge_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(20):
            itens = [gerador.randint(-100, 100) for _ in range(gerador.randint(0, 50))]
            self.assertEqual(merge_sort(itens), sorted(itens))
            self.assertEqual(
                merge_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_intercalar(self):
        self.assertEqual(intercalar([1, 4, 9], [2, 3, 10]), [1, 2, 3, 4, 9, 10])
        self.assertEqual(intercalar([], []), [])
        self.assertEqual(intercalar([5], []), [5])

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            merge_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            merge_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
