import random
import unittest

from algoritmos.heap_minimo import HeapMinimo


def esvaziar(heap):
    return [heap.extrair_minimo() for _ in range(len(heap))]


class TestHeapMinimo(unittest.TestCase):
    def verificar_propriedade(self, heap):
        itens = heap._itens
        for indice in range(1, len(itens)):
            self.assertLessEqual(itens[(indice - 1) // 2], itens[indice])

    def test_construcao_extrai_em_ordem(self):
        heap = HeapMinimo([5, 2, 8, 1, 9, 3])
        self.verificar_propriedade(heap)
        self.assertEqual(esvaziar(heap), [1, 2, 3, 5, 8, 9])

    def test_inserir_atualiza_minimo(self):
        heap = HeapMinimo()
        minimos = []
        for valor in [5, 7, 3, 4, 1]:
            heap.inserir(valor)
            minimos.append(heap.minimo())
        self.assertEqual(minimos, [5, 5, 3, 3, 1])

    def test_minimo_nao_remove(self):
        heap = HeapMinimo([2, 1])
        self.assertEqual(heap.minimo(), 1)
        self.assertEqual(len(heap), 2)

    def test_heap_vazio(self):
        heap = HeapMinimo()
        self.assertEqual(len(heap), 0)
        with self.assertRaises(ValueError):
            heap.minimo()
        with self.assertRaises(ValueError):
            heap.extrair_minimo()

    def test_um_elemento_e_reuso(self):
        heap = HeapMinimo([4])
        self.assertEqual(heap.extrair_minimo(), 4)
        self.assertEqual(len(heap), 0)
        heap.inserir(6)
        self.assertEqual(heap.minimo(), 6)

    def test_duplicados(self):
        self.assertEqual(esvaziar(HeapMinimo([2, 1, 2, 1])), [1, 1, 2, 2])

    def test_negativos(self):
        self.assertEqual(esvaziar(HeapMinimo([0, -5, 3, -1])), [-5, -1, 0, 3])

    def test_tuplas_como_prioridade(self):
        heap = HeapMinimo([(2, "ler"), (1, "pagar"), (3, "dormir")])
        self.assertEqual(heap.extrair_minimo(), (1, "pagar"))

    def test_nao_altera_lista_original(self):
        itens = [3, 2, 1]
        HeapMinimo(itens).extrair_minimo()
        self.assertEqual(itens, [3, 2, 1])

    def test_nan_e_rejeitado(self):
        with self.assertRaises(ValueError):
            HeapMinimo([1, float("nan")])
        heap = HeapMinimo([1])
        with self.assertRaises(ValueError):
            heap.inserir(float("nan"))
        self.assertEqual(len(heap), 1)

    def test_operacoes_aleatorias(self):
        gerador = random.Random(42)
        heap, referencia = HeapMinimo(), []
        for _ in range(1000):
            if referencia and gerador.random() < 0.4:
                menor = min(referencia)
                referencia.remove(menor)
                self.assertEqual(heap.extrair_minimo(), menor)
            else:
                valor = gerador.randint(-50, 50)
                referencia.append(valor)
                heap.inserir(valor)
            self.verificar_propriedade(heap)
        self.assertEqual(esvaziar(heap), sorted(referencia))


if __name__ == "__main__":
    unittest.main()
