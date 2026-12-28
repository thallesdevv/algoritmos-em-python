import random
import unittest

from algoritmos.tabela_hash import TabelaHash


class ChaveColidente:
    """Chave cujo hash é sempre igual, para forçar colisões."""

    def __init__(self, nome):
        self.nome = nome

    def __hash__(self):
        return 1

    def __eq__(self, outra):
        return isinstance(outra, ChaveColidente) and self.nome == outra.nome


class TestTabelaHash(unittest.TestCase):
    def test_insere_e_busca(self):
        tabela = TabelaHash()
        tabela.inserir("ana", 30)
        tabela.inserir(-5, "negativo")
        self.assertEqual(tabela.buscar("ana"), 30)
        self.assertEqual(tabela.buscar(-5), "negativo")
        self.assertEqual(len(tabela), 2)

    def test_tabela_vazia(self):
        tabela = TabelaHash()
        self.assertEqual(len(tabela), 0)
        self.assertEqual(list(tabela), [])
        self.assertIsNone(tabela.buscar("x"))
        self.assertNotIn("x", tabela)

    def test_chave_repetida_troca_o_valor(self):
        tabela = TabelaHash()
        tabela.inserir("x", 1)
        tabela.inserir("x", 2)
        self.assertEqual(tabela.buscar("x"), 2)
        self.assertEqual(len(tabela), 1)

    def test_valor_none_conta_como_presente(self):
        tabela = TabelaHash()
        tabela.inserir("x", None)
        self.assertIn("x", tabela)
        self.assertIsNone(tabela.buscar("x", "padrao"))

    def test_colisoes(self):
        tabela = TabelaHash()
        chaves = [ChaveColidente(i) for i in range(20)]
        for i, chave in enumerate(chaves):
            tabela.inserir(chave, i)
        self.assertEqual(tabela.remover(chaves[3]), 3)
        self.assertNotIn(chaves[3], tabela)
        for i, chave in enumerate(chaves):
            if i != 3:
                self.assertEqual(tabela.buscar(chave), i)

    def test_redimensiona_sem_perder_pares(self):
        tabela = TabelaHash(1)
        for i in range(100):
            tabela.inserir(i, i * i)
        self.assertGreater(tabela.capacidade, 100)
        self.assertEqual(len(tabela), 100)
        self.assertEqual(set(tabela.itens()), {(i, i * i) for i in range(100)})

    def test_remover_chave_inexistente(self):
        with self.assertRaises(ValueError):
            TabelaHash().remover("x")

    def test_capacidade_invalida(self):
        for capacidade in (0, -1):
            with self.assertRaises(ValueError):
                TabelaHash(capacidade)

    def test_chave_nao_hasheavel(self):
        with self.assertRaises(TypeError):
            TabelaHash().inserir([1, 2], "lista")

    def test_compara_com_dict(self):
        sorteio = random.Random(42)
        tabela, esperado = TabelaHash(), {}
        for _ in range(2000):
            chave = sorteio.randint(-50, 50)
            if chave in esperado and sorteio.random() < 0.5:
                self.assertEqual(tabela.remover(chave), esperado.pop(chave))
            else:
                valor = sorteio.random()
                tabela.inserir(chave, valor)
                esperado[chave] = valor
            self.assertEqual(len(tabela), len(esperado))
        self.assertEqual(dict(tabela.itens()), esperado)


if __name__ == "__main__":
    unittest.main()
