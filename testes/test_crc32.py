import unittest
import zlib

from algoritmos.crc32 import crc32, esta_integro, gerar_tabela


class TestCrc32(unittest.TestCase):
    def test_valores_conhecidos(self):
        self.assertEqual(crc32(b"123456789"), 0xCBF43926)
        self.assertEqual(
            crc32(b"The quick brown fox jumps over the lazy dog"), 0x414FA339
        )

    def test_entrada_vazia(self):
        self.assertEqual(crc32(b""), 0)

    def test_um_byte_igual_ao_zlib(self):
        for valor in range(256):
            dados = bytes([valor])
            self.assertEqual(crc32(dados), zlib.crc32(dados))

    def test_bytes_repetidos_igual_ao_zlib(self):
        for tamanho in (2, 31, 1000):
            for byte in (b"\x00", b"\xff"):
                dados = byte * tamanho
                self.assertEqual(crc32(dados), zlib.crc32(dados))

    def test_texto_com_acentos(self):
        dados = "codificação".encode("utf-8")
        self.assertEqual(crc32(dados), zlib.crc32(dados))

    def test_calculo_em_partes(self):
        dados = bytes(range(256))
        for corte in (0, 1, 100, 256):
            parcial = crc32(dados[:corte])
            self.assertEqual(crc32(dados[corte:], parcial), crc32(dados))

    def test_detecta_qualquer_bit_trocado(self):
        original = b"mensagem"
        esperado = crc32(original)
        self.assertTrue(esta_integro(original, esperado))
        for posicao in range(len(original) * 8):
            alterado = bytearray(original)
            alterado[posicao // 8] ^= 1 << (posicao % 8)
            self.assertFalse(esta_integro(bytes(alterado), esperado))

    def test_tabela_sem_repeticao(self):
        self.assertEqual(len(set(gerar_tabela())), 256)

    def test_crc_anterior_invalido(self):
        for invalido in (-1, 2**32):
            with self.assertRaises(ValueError):
                crc32(b"abc", invalido)


if __name__ == "__main__":
    unittest.main()
