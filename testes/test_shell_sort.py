import random
import unittest

from algoritmos.shell_sort import gerar_gaps, shell_sort


class TestShellSort(unittest.TestCase):
    def test_ordena_lista_comum(self):
        self.assertEqual(shell_sort([23, 4, 42, 15, 8, 16]), [4, 8, 15, 16, 23, 42])

    def test_lista_vazia(self):
        self.assertEqual(shell_sort([]), [])

    def test_um_elemento(self):
        self.assertEqual(shell_sort([42]), [42])

    def test_duplicados(self):
        self.assertEqual(shell_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negativos(self):
        self.assertEqual(shell_sort([0, -5, 3, -1]), [-5, -1, 0, 3])

    def test_ja_ordenada_e_invertida(self):
        self.assertEqual(shell_sort(list(range(50))), list(range(50)))
        self.assertEqual(shell_sort(list(range(50, 0, -1))), list(range(1, 51)))

    def test_decrescente(self):
        self.assertEqual(shell_sort([2, 9, -1, 5], decrescente=True), [9, 5, 2, -1])

    def test_floats(self):
        self.assertEqual(shell_sort([2.5, -0.5, 1.0]), [-0.5, 1.0, 2.5])

    def test_strings(self):
        self.assertEqual(shell_sort(["caio", "ana", "bia"]), ["ana", "bia", "caio"])

    def test_nao_modifica_entrada(self):
        original = [3, 1, 2]
        shell_sort(original)
        self.assertEqual(original, [3, 1, 2])

    def test_aceita_tupla_e_gerador(self):
        self.assertEqual(shell_sort((3, 1, 2)), [1, 2, 3])
        self.assertEqual(shell_sort(x for x in [3, 1, 2]), [1, 2, 3])

    def test_aleatorios(self):
        gerador = random.Random(0)
        for _ in range(30):
            itens = [
                gerador.randint(-1000, 1000) for _ in range(gerador.randint(0, 300))
            ]
            self.assertEqual(shell_sort(itens), sorted(itens))
            self.assertEqual(
                shell_sort(itens, decrescente=True), sorted(itens, reverse=True)
            )

    def test_lista_grande_usa_gaps_estendidos(self):
        gerador = random.Random(1)
        itens = [gerador.randint(-10**6, 10**6) for _ in range(3000)]
        self.assertEqual(shell_sort(itens), sorted(itens))

    def test_gerar_gaps(self):
        self.assertEqual(gerar_gaps(0), [])
        self.assertEqual(gerar_gaps(1), [])
        self.assertEqual(gerar_gaps(2), [1])
        self.assertEqual(gerar_gaps(20), [10, 4, 1])
        self.assertEqual(gerar_gaps(2000), [1577, 701, 301, 132, 57, 23, 10, 4, 1])

    def test_gerar_gaps_negativo_invalido(self):
        with self.assertRaises(ValueError):
            gerar_gaps(-1)

    def test_none_invalido(self):
        with self.assertRaises(ValueError):
            shell_sort(None)

    def test_tipos_incomparaveis(self):
        with self.assertRaises(TypeError):
            shell_sort([1, "a"])


if __name__ == "__main__":
    unittest.main()
