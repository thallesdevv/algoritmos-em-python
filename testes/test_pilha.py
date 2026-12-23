import unittest

from algoritmos.pilha import Pilha


class TestPilha(unittest.TestCase):
    def test_ultimo_a_entrar_e_o_primeiro_a_sair(self):
        pilha = Pilha()
        for valor in (1, -2, 3):
            pilha.empilhar(valor)
        self.assertEqual([pilha.desempilhar() for _ in range(3)], [3, -2, 1])
        self.assertTrue(pilha.esta_vazia())

    def test_pilha_nova_esta_vazia(self):
        pilha = Pilha()
        self.assertTrue(pilha.esta_vazia())
        self.assertEqual(len(pilha), 0)
        self.assertEqual(list(pilha), [])

    def test_operacoes_em_pilha_vazia_lancam_erro(self):
        pilha = Pilha()
        with self.assertRaises(IndexError):
            pilha.desempilhar()
        with self.assertRaises(IndexError):
            pilha.topo()
        self.assertEqual(len(pilha), 0)

    def test_topo_nao_remove(self):
        pilha = Pilha([5])
        self.assertEqual(pilha.topo(), 5)
        self.assertEqual(pilha.topo(), 5)
        self.assertEqual(len(pilha), 1)

    def test_reutiliza_depois_de_esvaziar(self):
        pilha = Pilha(["a"])
        pilha.desempilhar()
        pilha.empilhar("b")
        self.assertEqual(pilha.topo(), "b")
        self.assertEqual(len(pilha), 1)

    def test_duplicados(self):
        pilha = Pilha([7, 7, 7])
        self.assertEqual(pilha.desempilhar(), 7)
        self.assertEqual(len(pilha), 2)

    def test_none_e_um_item_valido(self):
        pilha = Pilha([None])
        self.assertFalse(pilha.esta_vazia())
        self.assertIsNone(pilha.desempilhar())
        self.assertTrue(pilha.esta_vazia())

    def test_iterar_vai_do_topo_a_base_sem_remover(self):
        pilha = Pilha([1, 2, 3])
        self.assertEqual(list(pilha), [3, 2, 1])
        self.assertEqual(len(pilha), 3)

    def test_pilhas_sao_independentes(self):
        primeira, segunda = Pilha(), Pilha()
        primeira.empilhar(1)
        self.assertTrue(segunda.esta_vazia())

    def test_repr_mostra_da_base_ao_topo(self):
        self.assertEqual(repr(Pilha([1, 2])), "Pilha([1, 2])")


if __name__ == "__main__":
    unittest.main()
