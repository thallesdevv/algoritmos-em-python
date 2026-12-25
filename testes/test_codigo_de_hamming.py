import unittest

from algoritmos.codigo_de_hamming import codificar, decodificar, localizar_erro


def trocar_bit(palavra: str, posicao: int) -> str:
    """Inverte o bit da posição informada, contada a partir de 1."""
    trocado = "0" if palavra[posicao - 1] == "1" else "1"
    return palavra[: posicao - 1] + trocado + palavra[posicao:]


class TestCodigoDeHamming(unittest.TestCase):
    def test_codifica_hamming_7_4(self):
        self.assertEqual(codificar("1011"), "0110011")

    def test_codifica_oito_bits(self):
        self.assertEqual(codificar("10011010"), "011100101010")

    def test_um_unico_bit(self):
        self.assertEqual(codificar("0"), "000")
        self.assertEqual(codificar("1"), "111")

    def test_ida_e_volta_sem_erro(self):
        for tamanho in range(1, 9):
            for valor in range(2**tamanho):
                dados = format(valor, f"0{tamanho}b")
                with self.subTest(dados=dados):
                    palavra = codificar(dados)
                    self.assertEqual(localizar_erro(palavra), 0)
                    self.assertEqual(decodificar(palavra), dados)

    def test_corrige_erro_em_qualquer_posicao(self):
        for dados in ("1", "1011", "00000", "10011010", "11110000101"):
            palavra = codificar(dados)
            for posicao in range(1, len(palavra) + 1):
                with self.subTest(dados=dados, posicao=posicao):
                    recebida = trocar_bit(palavra, posicao)
                    self.assertEqual(localizar_erro(recebida), posicao)
                    self.assertEqual(decodificar(recebida), dados)

    def test_sindrome_fora_da_palavra(self):
        # Erros nas posições 2 e 4 de uma palavra de 5 bits: 2 ^ 4 = 6 > 5.
        recebida = trocar_bit(trocar_bit(codificar("10"), 2), 4)
        with self.assertRaises(ValueError):
            decodificar(recebida)

    def test_sequencia_vazia(self):
        for funcao in (codificar, localizar_erro, decodificar):
            with self.subTest(funcao=funcao.__name__):
                with self.assertRaises(ValueError):
                    funcao("")

    def test_caracteres_invalidos(self):
        for funcao in (codificar, localizar_erro, decodificar):
            with self.subTest(funcao=funcao.__name__):
                with self.assertRaises(ValueError):
                    funcao("10a")

    def test_tamanho_de_palavra_invalido(self):
        for palavra in ("0", "00", "0000", "00000000"):
            with self.subTest(palavra=palavra):
                with self.assertRaises(ValueError):
                    decodificar(palavra)


if __name__ == "__main__":
    unittest.main()
