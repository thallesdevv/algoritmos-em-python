import unittest

from algoritmos.filtro_de_bloom import FiltroDeBloom


class TestFiltroDeBloom(unittest.TestCase):
    def test_filtro_vazio_nao_contem_nada(self):
        filtro = FiltroDeBloom(10)
        self.assertNotIn("ana", filtro)
        self.assertNotIn("", filtro)
        self.assertEqual(filtro.taxa_de_erro_atual(), 0)

    def test_nunca_ha_falso_negativo(self):
        filtro = FiltroDeBloom(1000)
        itens = [f"item {i}" for i in range(1000)]
        for item in itens:
            filtro.adicionar(item)
        self.assertTrue(all(item in filtro for item in itens))

    def test_falsos_positivos_perto_da_taxa_pedida(self):
        for taxa in (0.1, 0.01):
            with self.subTest(taxa=taxa):
                filtro = FiltroDeBloom(2000, taxa)
                for i in range(2000):
                    filtro.adicionar(f"presente {i}")
                erros = sum(f"ausente {i}" in filtro for i in range(20000))
                self.assertGreater(erros / 20000, taxa / 2)
                self.assertLess(erros / 20000, taxa * 1.5)
                self.assertAlmostEqual(
                    filtro.taxa_de_erro_atual(), taxa, delta=taxa / 4
                )

    def test_tamanhos_ideais(self):
        filtro = FiltroDeBloom(1000, 0.01)
        self.assertEqual(filtro.total_de_bits, 9586)
        self.assertEqual(filtro.total_de_hashes, 7)

    def test_item_repetido_nao_muda_o_filtro(self):
        filtro = FiltroDeBloom(10)
        filtro.adicionar("ana")
        antes = filtro.taxa_de_erro_atual()
        filtro.adicionar("ana")
        self.assertEqual(filtro.taxa_de_erro_atual(), antes)

    def test_texto_vazio_e_acentos(self):
        filtro = FiltroDeBloom(10)
        filtro.adicionar("")
        filtro.adicionar("ação")
        self.assertIn("", filtro)
        self.assertIn("ação", filtro)
        self.assertIn("ação".encode("utf-8"), filtro)
        self.assertNotIn("acao", filtro)

    def test_acima_da_capacidade_mantem_os_itens(self):
        filtro = FiltroDeBloom(1, 0.5)
        for i in range(50):
            filtro.adicionar(str(i))
        self.assertTrue(all(str(i) in filtro for i in range(50)))
        self.assertEqual(filtro.taxa_de_erro_atual(), 1)

    def test_taxa_de_erro_alta_usa_ao_menos_um_bit_e_um_hash(self):
        filtro = FiltroDeBloom(1, 0.99)
        self.assertEqual(filtro.total_de_bits, 1)
        self.assertEqual(filtro.total_de_hashes, 1)
        self.assertNotIn("ana", filtro)

    def test_uniao(self):
        a, b, esperado = (FiltroDeBloom(100) for _ in range(3))
        for i in range(50):
            a.adicionar(f"a{i}")
            b.adicionar(f"b{i}")
            esperado.adicionar(f"a{i}")
            esperado.adicionar(f"b{i}")
        bits_de_a = bytes(a._bits)
        self.assertEqual(a.uniao(b)._bits, esperado._bits)
        self.assertEqual(a._bits, bits_de_a)

    def test_uniao_de_tamanhos_diferentes(self):
        with self.assertRaises(ValueError):
            FiltroDeBloom(10).uniao(FiltroDeBloom(11))
        with self.assertRaises(ValueError):
            FiltroDeBloom(10, 0.01).uniao(FiltroDeBloom(10, 0.1))

    def test_capacidade_invalida(self):
        for capacidade in (0, -5, 2.5):
            with self.subTest(capacidade=capacidade):
                with self.assertRaises(ValueError):
                    FiltroDeBloom(capacidade)

    def test_taxa_de_erro_invalida(self):
        for taxa in (0, 1, -0.1, 1.5, float("nan")):
            with self.subTest(taxa=taxa):
                with self.assertRaises(ValueError):
                    FiltroDeBloom(10, taxa)


if __name__ == "__main__":
    unittest.main()
