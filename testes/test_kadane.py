import random
import unittest

from algoritmos.kadane import intervalo_maximo, soma_maxima, subarray_maximo


class TestKadane(unittest.TestCase):
    def test_caso_classico(self):
        numeros = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        self.assertEqual(intervalo_maximo(numeros), (6, 3, 7))
        self.assertEqual(soma_maxima(numeros), 6)
        self.assertEqual(subarray_maximo(numeros), [4, -1, 2, 1])

    def test_um_elemento(self):
        self.assertEqual(intervalo_maximo([7]), (7, 0, 1))
        self.assertEqual(intervalo_maximo([-7]), (-7, 0, 1))

    def test_todos_positivos_usa_a_lista_inteira(self):
        self.assertEqual(subarray_maximo([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_todos_negativos_escolhe_o_maior(self):
        self.assertEqual(intervalo_maximo([-8, -3, -6, -2, -5]), (-2, 3, 4))

    def test_zeros(self):
        self.assertEqual(soma_maxima([0, 0, 0]), 0)
        self.assertEqual(soma_maxima([-1, 0, -2]), 0)

    def test_empate_retorna_o_primeiro(self):
        self.assertEqual(intervalo_maximo([3, -5, 3]), (3, 0, 1))
        self.assertEqual(intervalo_maximo([-1, -1]), (-1, 0, 1))

    def test_trecho_no_fim(self):
        self.assertEqual(intervalo_maximo([2, -10, 4, 5]), (9, 2, 4))

    def test_numeros_reais(self):
        self.assertAlmostEqual(soma_maxima([0.5, -1.0, 1.5, 0.25]), 1.75)

    def test_nao_altera_a_entrada(self):
        numeros = [1, -2, 3]
        subarray_maximo(numeros)
        self.assertEqual(numeros, [1, -2, 3])

    def test_vazia_lanca_erro(self):
        for funcao in (intervalo_maximo, soma_maxima, subarray_maximo):
            with self.subTest(funcao=funcao.__name__):
                with self.assertRaises(ValueError):
                    funcao([])

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(200):
            tamanho = gerador.randint(1, 12)
            numeros = [gerador.randint(-10, 10) for _ in range(tamanho)]
            esperado = max(
                sum(numeros[inicio:fim])
                for inicio in range(tamanho)
                for fim in range(inicio + 1, tamanho + 1)
            )
            soma, inicio, fim = intervalo_maximo(numeros)
            self.assertEqual(soma, esperado)
            self.assertEqual(sum(numeros[inicio:fim]), esperado)


if __name__ == "__main__":
    unittest.main()
