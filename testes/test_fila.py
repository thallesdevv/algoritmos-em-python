import unittest

from algoritmos.fila import Fila


class TestFila(unittest.TestCase):
    def test_ordem_fifo(self):
        fila = Fila()
        for valor in (1, 2, 3):
            fila.enfileirar(valor)
        self.assertEqual([fila.desenfileirar() for _ in range(3)], [1, 2, 3])
        self.assertTrue(fila.esta_vazia())

    def test_fila_vazia(self):
        fila = Fila()
        self.assertTrue(fila.esta_vazia())
        self.assertEqual(len(fila), 0)
        self.assertEqual(list(fila), [])

    def test_operacoes_invalidas_na_fila_vazia(self):
        fila = Fila()
        with self.assertRaises(IndexError):
            fila.desenfileirar()
        with self.assertRaises(IndexError):
            fila.frente()
        self.assertEqual(len(fila), 0)

    def test_um_elemento_e_reuso_depois_de_esvaziar(self):
        fila = Fila([7])
        self.assertEqual(fila.desenfileirar(), 7)
        with self.assertRaises(IndexError):
            fila.desenfileirar()
        fila.enfileirar(8)
        self.assertEqual(fila.frente(), 8)

    def test_frente_nao_remove(self):
        fila = Fila([1, 2])
        self.assertEqual(fila.frente(), 1)
        self.assertEqual(fila.frente(), 1)
        self.assertEqual(len(fila), 2)

    def test_duplicados_negativos_e_none(self):
        itens = [-1, -1, None, 0]
        fila = Fila(itens)
        self.assertEqual([fila.desenfileirar() for _ in itens], itens)

    def test_da_a_volta_no_vetor_sem_crescer(self):
        fila = Fila(range(6))
        capacidade = len(fila._vetor)
        for valor in range(6, 100):
            self.assertEqual(fila.desenfileirar(), valor - 6)
            fila.enfileirar(valor)
        self.assertEqual(list(fila), list(range(94, 100)))
        self.assertEqual(len(fila._vetor), capacidade)

    def test_cresce_com_itens_dando_a_volta(self):
        fila = Fila(range(8))
        for _ in range(5):
            fila.desenfileirar()
        for valor in range(8, 40):
            fila.enfileirar(valor)
        self.assertEqual(len(fila), 35)
        self.assertEqual(list(fila), list(range(5, 40)))

    def test_iterar_nao_altera_a_fila(self):
        fila = Fila("abc")
        self.assertEqual(list(fila), ["a", "b", "c"])
        self.assertEqual(list(fila), ["a", "b", "c"])
        self.assertEqual(len(fila), 3)

    def test_nao_altera_a_lista_original(self):
        itens = [1, 2, 3]
        fila = Fila(itens)
        fila.desenfileirar()
        fila.enfileirar(4)
        self.assertEqual(itens, [1, 2, 3])

    def test_repr(self):
        self.assertEqual(repr(Fila([1, "a"])), "Fila([1, 'a'])")


if __name__ == "__main__":
    unittest.main()
