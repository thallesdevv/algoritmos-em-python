import unittest

from algoritmos.validacao_cpf import (
    calcular_digitos_verificadores,
    formatar_cpf,
    validar_cpf,
)


class TestCalcularDigitosVerificadores(unittest.TestCase):
    def test_bases_conhecidas(self):
        self.assertEqual(calcular_digitos_verificadores("123456789"), "09")
        self.assertEqual(calcular_digitos_verificadores("111444777"), "35")

    def test_base_invalida(self):
        for base in ("", "12345678", "1234567890", "12345678a", "123.456.789"):
            with self.subTest(base=base), self.assertRaises(ValueError):
                calcular_digitos_verificadores(base)


class TestValidarCpf(unittest.TestCase):
    def test_valido_com_e_sem_pontuacao(self):
        for cpf in ("123.456.789-09", "12345678909", "111.444.777-35"):
            with self.subTest(cpf=cpf):
                self.assertTrue(validar_cpf(cpf))

    def test_zeros_a_esquerda(self):
        self.assertTrue(validar_cpf("00000000191"))

    def test_digito_verificador_errado(self):
        self.assertFalse(validar_cpf("123.456.789-19"))
        self.assertFalse(validar_cpf("123.456.789-08"))

    def test_erro_em_um_unico_digito(self):
        cpf = "11144477735"
        for i, original in enumerate(cpf):
            for digito in "0123456789":
                if digito != original:
                    alterado = cpf[:i] + digito + cpf[i + 1 :]
                    with self.subTest(alterado=alterado):
                        self.assertFalse(validar_cpf(alterado))

    def test_erro_de_um_digito_que_escapa(self):
        # Os restos 0 e 1 geram o mesmo verificador, então os dois são válidos.
        self.assertTrue(validar_cpf("82009675304"))
        self.assertTrue(validar_cpf("72009675304"))

    def test_digitos_repetidos(self):
        for digito in "0123456789":
            with self.subTest(digito=digito):
                self.assertFalse(validar_cpf(digito * 11))

    def test_tamanho_errado(self):
        for cpf in ("", "1", "1234567890", "123456789090"):
            with self.subTest(cpf=cpf):
                self.assertFalse(validar_cpf(cpf))

    def test_formato_errado(self):
        for cpf in (
            "123.456.78909",
            "123-456-789.09",
            "-2345678909",
            "1234567890a",
            " 12345678909",
            "12345678909\n",
            "١٢٣٤٥٦٧٨٩٠٩",
        ):
            with self.subTest(cpf=cpf):
                self.assertFalse(validar_cpf(cpf))


class TestFormatarCpf(unittest.TestCase):
    def test_formata(self):
        self.assertEqual(formatar_cpf("12345678909"), "123.456.789-09")

    def test_ja_formatado(self):
        self.assertEqual(formatar_cpf("123.456.789-09"), "123.456.789-09")

    def test_invalido(self):
        for cpf in ("", "12345678900", "11111111111"):
            with self.subTest(cpf=cpf), self.assertRaises(ValueError):
                formatar_cpf(cpf)


if __name__ == "__main__":
    unittest.main()
