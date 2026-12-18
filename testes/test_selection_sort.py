import random
import unittest

from algoritmos.selection_sort import selection_sort


class TestSelectionSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(selection_sort([64, 25, 12, 22, 11]), [11, 12, 22, 25, 64])

    def test_lista_vazia(self):
        self.assertEqual(selection_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(selection_sort([42]), [42])

    def test_duplicados(self):
        self.assertEqual(selection_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negativos(self):
        self.assertEqual(selection_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(selection_sort([1, 2, 3, 4]), [1, 2, 3, 4])
        self.assertEqual(selection_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_decrescente(self):
        self.assertEqual(
            selection_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1]
        )

    def test_floats(self):
        self.assertEqual(selection_sort([2.5, -0.5, 1.0]), [-0.5, 1.0, 2.5])

    def test_strings(self):
        self.assertEqual(
            selection_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"]
        )

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        selection_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(selection_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(selection_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(20):
            itens = [gerador.randint(-100, 100) for _ in range(gerador.randint(0, 30))]
            self.assertEqual(selection_sort(itens), sorted(itens))
            self.assertEqual(
                selection_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            selection_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            selection_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
