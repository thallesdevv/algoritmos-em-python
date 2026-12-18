import random
import unittest

from algoritmos.heap_sort import afundar, construir_heap, heap_sort


def _eh_heap_maximo(itens):
    return all(
        itens[(i - 1) // 2] >= itens[i] for i in range(1, len(itens))
    )


class TestHeapSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(heap_sort([12, 11, 13, 5, 6, 7]), [5, 6, 7, 11, 12, 13])

    def test_lista_vazia(self):
        self.assertEqual(heap_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(heap_sort([42]), [42])

    def test_dois_elementos(self):
        self.assertEqual(heap_sort([2, 1]), [1, 2])
        self.assertEqual(heap_sort([1, 2]), [1, 2])

    def test_duplicados(self):
        self.assertEqual(heap_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_todos_iguais(self):
        self.assertEqual(heap_sort([7] * 500), [7] * 500)

    def test_negativos(self):
        self.assertEqual(heap_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(heap_sort(list(range(1000))), list(range(1000)))
        self.assertEqual(heap_sort(list(range(1000, 0, -1))), list(range(1, 1001)))

    def test_decrescente(self):
        self.assertEqual(heap_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1])

    def test_floats_e_strings(self):
        self.assertEqual(heap_sort([2.5, -0.5, 1.0]), [-0.5, 1.0, 2.5])
        self.assertEqual(heap_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"])

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        heap_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(heap_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(heap_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(30):
            itens = [gerador.randint(-50, 50) for _ in range(gerador.randint(0, 80))]
            self.assertEqual(heap_sort(itens), sorted(itens))
            self.assertEqual(
                heap_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_construir_heap(self):
        gerador = random.Random(1)
        for _ in range(20):
            itens = [gerador.randint(-20, 20) for _ in range(gerador.randint(0, 40))]
            construir_heap(itens)
            self.assertTrue(_eh_heap_maximo(itens))

    def test_afundar(self):
        lista = [1, 9, 8, 3, 4]
        afundar(lista, 0, len(lista))
        self.assertEqual(lista, [9, 4, 8, 3, 1])

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            heap_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            heap_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
