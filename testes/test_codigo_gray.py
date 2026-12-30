import unittest

from algoritmos.codigo_gray import (
    codificar_gray,
    decodificar_gray,
    sequencia_gray,
)


class TestCodigoGray(unittest.TestCase):
    def test_valores_conhecidos(self):
        codigos = [codificar_gray(n) for n in range(8)]
        self.assertEqual(codigos, [0, 1, 3, 2, 6, 7, 5, 4])

    def test_zero(self):
        self.assertEqual(codificar_gray(0), 0)
        self.assertEqual(decodificar_gray(0), 0)

    def test_decodificar_desfaz_codificar(self):
        for numero in range(2048):
            self.assertEqual(decodificar_gray(codificar_gray(numero)), numero)

    def test_numero_grande(self):
        numero = 2**200 + 12345
        self.assertEqual(decodificar_gray(codificar_gray(numero)), numero)

    def test_vizinhos_diferem_em_um_bit(self):
        for bits in range(1, 9):
            sequencia = sequencia_gray(bits)
            # Inclui o par (último, primeiro), pois o código é cíclico.
            for atual, seguinte in zip(sequencia, sequencia[1:] + sequencia[:1]):
                diferencas = sum(a != b for a, b in zip(atual, seguinte))
                self.assertEqual(diferencas, 1)

    def test_sequencia_tem_todos_os_codigos_sem_repetir(self):
        sequencia = sequencia_gray(6)
        self.assertEqual(len(sequencia), 64)
        self.assertEqual({int(codigo, 2) for codigo in sequencia}, set(range(64)))
        self.assertTrue(all(len(codigo) == 6 for codigo in sequencia))

    def test_sequencias_pequenas(self):
        self.assertEqual(sequencia_gray(0), [""])
        self.assertEqual(sequencia_gray(1), ["0", "1"])

    def test_entradas_negativas(self):
        for funcao in (codificar_gray, decodificar_gray, sequencia_gray):
            with self.subTest(funcao=funcao.__name__):
                with self.assertRaises(ValueError):
                    funcao(-1)


if __name__ == "__main__":
    unittest.main()
