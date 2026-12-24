"""Validação de CPF.

O CPF tem 11 dígitos: 9 de base e 2 verificadores, calculados a partir dos
anteriores. Cada verificador é uma soma ponderada módulo 11: os pesos decrescem
até 2 da esquerda para a direita, e o dígito é 11 menos o resto da soma por 11,
ou 0 quando o resto é menor que 2. O segundo verificador inclui o primeiro na
conta. Isso detecta quase todo erro de digitação em um único dígito; alguns
escapam porque os restos 0 e 1 geram o mesmo verificador.

Sequências de um só dígito repetido, como 111.111.111-11, passam na conta, mas
não são CPFs válidos e precisam ser recusadas à parte.

A validação só verifica a consistência dos dígitos: não diz se o CPF existe na
Receita Federal.

Complexidade: O(1) de tempo e de memória, pois o número de dígitos é fixo.
"""

import re

# Aceita só os dígitos ou a pontuação completa. Usa [0-9] porque \d também
# reconhece dígitos de outros alfabetos.
_FORMATO_CPF = re.compile(
    r"[0-9]{11}|[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}"
)
_FORMATO_BASE = re.compile(r"[0-9]{9}")


def _digito_verificador(digitos: str) -> int:
    """Calcula o dígito verificador que vem logo depois de ``digitos``.

    >>> _digito_verificador("123456789")
    0
    >>> _digito_verificador("1234567890")
    9
    """
    peso_inicial = len(digitos) + 1
    soma = sum(
        int(digito) * (peso_inicial - i) for i, digito in enumerate(digitos)
    )
    resto = soma % 11
    return 0 if resto < 2 else 11 - resto


def calcular_digitos_verificadores(base: str) -> str:
    """Retorna os dois dígitos verificadores dos 9 primeiros dígitos de um CPF.

    Lança ValueError se ``base`` não tiver exatamente 9 dígitos.

    >>> calcular_digitos_verificadores("123456789")
    '09'
    >>> calcular_digitos_verificadores("111444777")
    '35'
    """
    if not _FORMATO_BASE.fullmatch(base):
        raise ValueError("a base deve ter exatamente 9 dígitos")
    primeiro = _digito_verificador(base)
    segundo = _digito_verificador(f"{base}{primeiro}")
    return f"{primeiro}{segundo}"


def validar_cpf(cpf: str) -> bool:
    """Indica se ``cpf`` é válido, com ou sem a pontuação usual.

    Textos fora dos formatos ``00000000000`` e ``000.000.000-00`` são inválidos.

    >>> validar_cpf("123.456.789-09")
    True
    >>> validar_cpf("12345678909")
    True
    >>> validar_cpf("123.456.789-00")
    False
    >>> validar_cpf("111.111.111-11")
    False
    """
    if not _FORMATO_CPF.fullmatch(cpf):
        return False
    digitos = cpf.replace(".", "").replace("-", "")
    if digitos == digitos[0] * 11:
        return False
    return digitos[9:] == calcular_digitos_verificadores(digitos[:9])


def formatar_cpf(cpf: str) -> str:
    """Retorna ``cpf`` no formato ``000.000.000-00``.

    Lança ValueError se ``cpf`` não for válido.

    >>> formatar_cpf("12345678909")
    '123.456.789-09'
    >>> formatar_cpf("111.444.777-35")
    '111.444.777-35'
    """
    if not validar_cpf(cpf):
        raise ValueError("CPF inválido")
    digitos = cpf.replace(".", "").replace("-", "")
    return f"{digitos[:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:]}"
