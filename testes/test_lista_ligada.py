import unittest

from algoritmos.lista_ligada import ListaLigada


class TestListaLigada(unittest.TestCase):
    def test_insere_nas_duas_pontas(self):
        lista = ListaLigada()
        lista.inserir_no_inicio(2)
        lista.inserir_no_fim(3)
        lista.inserir_no_inicio(1)
        self.assertEqual(list(lista), [1, 2, 3])
        self.assertEqual(len(lista), 3)

    def test_lista_vazia(self):
        lista = ListaLigada()
        self.assertTrue(lista.esta_vazia())
        self.assertEqual(len(lista), 0)
        self.assertEqual(list(lista), [])
        self.assertEqual(lista.buscar(1), -1)

    def test_operacoes_invalidas_na_lista_vazia(self):
        lista = ListaLigada()
        with self.assertRaises(IndexError):
            lista.remover_do_inicio()
        with self.assertRaises(ValueError):
            lista.remover(1)
        self.assertEqual(len(lista), 0)

    def test_remover_do_inicio_ate_esvaziar_e_reusar(self):
        lista = ListaLigada([1, 2])
        self.assertEqual(lista.remover_do_inicio(), 1)
        self.assertEqual(lista.remover_do_inicio(), 2)
        self.assertTrue(lista.esta_vazia())
        lista.inserir_no_fim(3)
        self.assertEqual(list(lista), [3])

    def test_remover_primeiro_meio_e_ultimo(self):
        for valor, esperado in ((1, [2, 3]), (2, [1, 3]), (3, [1, 2])):
            with self.subTest(valor=valor):
                lista = ListaLigada([1, 2, 3])
                lista.remover(valor)
                self.assertEqual(list(lista), esperado)
                self.assertEqual(len(lista), 2)
                # O fim precisa continuar correto depois da remoção.
                lista.inserir_no_fim(4)
                self.assertEqual(list(lista), esperado + [4])

    def test_remover_unico_elemento(self):
        lista = ListaLigada([7])
        lista.remover(7)
        self.assertTrue(lista.esta_vazia())
        lista.inserir_no_fim(8)
        self.assertEqual(list(lista), [8])

    def test_remover_so_a_primeira_ocorrencia(self):
        lista = ListaLigada([-1, 5, -1, 5])
        lista.remover(5)
        self.assertEqual(list(lista), [-1, -1, 5])

    def test_remover_valor_ausente_nao_altera_a_lista(self):
        lista = ListaLigada([1, 2])
        with self.assertRaises(ValueError):
            lista.remover(3)
        self.assertEqual(list(lista), [1, 2])
        self.assertEqual(len(lista), 2)

    def test_buscar(self):
        lista = ListaLigada([4, None, -2, 4])
        self.assertEqual(lista.buscar(4), 0)
        self.assertEqual(lista.buscar(None), 1)
        self.assertEqual(lista.buscar(-2), 2)
        self.assertEqual(lista.buscar(9), -1)

    def test_inverter(self):
        for itens in ([], [1], [1, 2], [3, 1, 3, 2]):
            with self.subTest(itens=itens):
                lista = ListaLigada(itens)
                lista.inverter()
                self.assertEqual(list(lista), itens[::-1])
                self.assertEqual(len(lista), len(itens))
                lista.inserir_no_fim(0)
                self.assertEqual(list(lista), itens[::-1] + [0])

    def test_nao_altera_a_lista_original(self):
        itens = [1, 2, 3]
        lista = ListaLigada(itens)
        lista.remover_do_inicio()
        lista.inverter()
        self.assertEqual(itens, [1, 2, 3])

    def test_repr(self):
        self.assertEqual(repr(ListaLigada([1, "a"])), "ListaLigada([1, 'a'])")


if __name__ == "__main__":
    unittest.main()
