import random
import unittest
from collections import OrderedDict

from algoritmos.lru_cache import CacheLRU


def cache_com(capacidade, *itens):
    cache = CacheLRU(capacidade)
    for chave, valor in itens:
        cache.guardar(chave, valor)
    return cache


class TestCacheLRU(unittest.TestCase):
    def test_guarda_e_obtem(self):
        cache = cache_com(2, ("a", 1), ("b", 2))
        self.assertEqual(cache.obter("a"), 1)
        self.assertEqual(cache.obter("b"), 2)

    def test_cache_vazio(self):
        cache = CacheLRU(3)
        self.assertEqual(len(cache), 0)
        self.assertEqual(list(cache), [])
        self.assertIsNone(cache.obter("a"))

    def test_chave_ausente_retorna_padrao(self):
        self.assertEqual(cache_com(1, ("a", 1)).obter("b", -1), -1)

    def test_valor_none_nao_e_confundido_com_ausencia(self):
        cache = cache_com(1, ("a", None))
        self.assertIsNone(cache.obter("a", "padrao"))
        self.assertIn("a", cache)

    def test_descarta_o_menos_recente(self):
        cache = cache_com(2, ("a", 1), ("b", 2), ("c", 3))
        self.assertNotIn("a", cache)
        self.assertEqual(list(cache), ["b", "c"])

    def test_obter_renova_a_chave(self):
        cache = cache_com(2, ("a", 1), ("b", 2))
        cache.obter("a")
        cache.guardar("c", 3)
        self.assertEqual(list(cache), ["a", "c"])

    def test_guardar_chave_repetida_atualiza_e_renova(self):
        cache = cache_com(2, ("a", 1), ("b", 2), ("a", 10))
        self.assertEqual(len(cache), 2)
        self.assertEqual(list(cache), ["b", "a"])
        self.assertEqual(cache.obter("a"), 10)

    def test_consultar_presenca_nao_renova(self):
        cache = cache_com(2, ("a", 1), ("b", 2))
        self.assertIn("a", cache)
        cache.guardar("c", 3)
        self.assertNotIn("a", cache)

    def test_capacidade_um(self):
        cache = cache_com(1, ("a", 1), ("b", 2))
        self.assertEqual(list(cache), ["b"])
        self.assertEqual(cache.obter("b"), 2)

    def test_remover_do_meio_e_reutilizar(self):
        cache = cache_com(3, ("a", 1), ("b", 2), ("c", 3))
        self.assertEqual(cache.remover("b"), 2)
        self.assertEqual(list(cache), ["a", "c"])
        cache.guardar("d", 4)
        self.assertEqual(list(cache), ["a", "c", "d"])

    def test_remover_chave_ausente(self):
        with self.assertRaises(ValueError):
            CacheLRU(1).remover("a")

    def test_capacidade_invalida(self):
        for capacidade in (0, -1, 1.5, "2", None, True):
            with self.subTest(capacidade=capacidade):
                with self.assertRaises(ValueError):
                    CacheLRU(capacidade)

    def test_chave_nao_hasheavel_nao_altera_o_cache(self):
        cache = cache_com(1, ("a", 1))
        with self.assertRaises(TypeError):
            cache.guardar([], 2)
        self.assertEqual(list(cache), ["a"])

    def test_compara_com_ordered_dict(self):
        gerador = random.Random(42)
        cache, referencia = CacheLRU(5), OrderedDict()
        for valor in range(2000):
            chave = gerador.randint(-5, 5)
            if gerador.random() < 0.5:
                cache.guardar(chave, valor)
                referencia[chave] = valor
                referencia.move_to_end(chave)
                if len(referencia) > 5:
                    referencia.popitem(last=False)
            else:
                self.assertEqual(cache.obter(chave), referencia.get(chave))
                if chave in referencia:
                    referencia.move_to_end(chave)
            self.assertEqual(list(cache), list(referencia))


if __name__ == "__main__":
    unittest.main()
