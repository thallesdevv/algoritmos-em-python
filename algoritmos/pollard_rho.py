"""Fatoração rápida (rho de Pollard).

Encontra um divisor de um número composto n sem testar os candidatos um a um.
A sequência x -> x² + c (mod n) se comporta como se fosse aleatória. Olhada
módulo um fator primo p, ela só tem p valores possíveis e, pelo paradoxo do
aniversário, costuma se repetir depois de cerca de √p passos. O desenho dessa
sequência, uma cauda que entra num ciclo, lembra a letra grega ρ (rho).

A repetição é detectada com o método de Floyd: a tartaruga dá um passo por vez
e a lebre dá dois. Quando as duas coincidem módulo p, a diferença entre elas é
múltipla de p, e o mdc dessa diferença com n revela um divisor. Se o mdc for o
próprio n, a tentativa falhou e basta trocar a constante c.

Para a fatoração completa, cada parte é dividida até só restarem primos,
reconhecidos pelo teste de Miller-Rabin. Com as bases usadas aqui, o teste é
exato para números menores que 3.317.044.064.679.887.385.961.981 (cerca de
3,3 * 10^24). Acima disso, um composto ainda poderia passar por primo, embora
isso seja extremamente improvável para números comuns.

Complexidade: O(√p) passos esperados para achar um fator primo p, ou seja,
O(n^(1/4)) no pior caso, contra O(√n) da divisão por tentativa. A estimativa é
heurística. Memória: O(1) para achar um divisor e O(log n) para guardar todos
os fatores.
"""

from algoritmos.mdc_euclides import mdc

_PRIMOS_PEQUENOS = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def _validar(numero: int, minimo: int) -> None:
    if isinstance(numero, bool) or not isinstance(numero, int):
        raise ValueError("o número deve ser inteiro")
    if numero < minimo:
        raise ValueError(f"o número deve ser maior ou igual a {minimo}")


def _passa_em_miller_rabin(numero: int) -> bool:
    """Indica se ``numero`` é primo pelo teste de Miller-Rabin."""
    if numero < 2:
        return False
    for primo in _PRIMOS_PEQUENOS:
        if numero % primo == 0:
            return numero == primo

    # Escreve numero - 1 como impar * 2^dobras.
    impar, dobras = numero - 1, 0
    while impar % 2 == 0:
        impar //= 2
        dobras += 1

    for base in _PRIMOS_PEQUENOS:
        valor = pow(base, impar, numero)
        if valor in (1, numero - 1):
            continue
        for _ in range(dobras - 1):
            valor = valor * valor % numero
            if valor == numero - 1:
                break
        else:
            return False
    return True


def _procurar_divisor(composto: int) -> int:
    """Retorna um divisor próprio de ``composto``, que não pode ser primo."""
    for primo in _PRIMOS_PEQUENOS:
        if composto % primo == 0:
            return primo

    constante = 1
    while True:
        tartaruga = lebre = 2
        divisor = 1
        while divisor == 1:
            tartaruga = (tartaruga * tartaruga + constante) % composto
            lebre = (lebre * lebre + constante) % composto
            lebre = (lebre * lebre + constante) % composto
            divisor = mdc(abs(tartaruga - lebre), composto)
        if divisor != composto:
            return divisor
        constante += 1


def encontrar_divisor(numero: int) -> int:
    """Retorna um divisor de ``numero`` diferente de 1 e dele próprio.

    O divisor não é necessariamente primo nem o menor de todos. Se ``numero``
    for primo, não há divisor próprio e a função lança ``ValueError``.

    >>> encontrar_divisor(15)
    3
    >>> encontrar_divisor(8051) in (83, 97)
    True
    """
    _validar(numero, 2)
    if _passa_em_miller_rabin(numero):
        raise ValueError("um número primo não tem divisor próprio")
    return _procurar_divisor(numero)


def fatorar_pollard_rho(numero: int) -> list[int]:
    """Retorna os fatores primos de ``numero`` em ordem crescente, com repetição.

    O número 1 é o produto vazio, por isso não tem fatores.

    >>> fatorar_pollard_rho(360)
    [2, 2, 2, 3, 3, 5]
    >>> fatorar_pollard_rho(1_000_000_016_000_000_063)
    [1000000007, 1000000009]
    >>> fatorar_pollard_rho(1)
    []
    """
    _validar(numero, 1)
    fatores: list[int] = []
    pendentes = [numero] if numero > 1 else []
    while pendentes:
        parte = pendentes.pop()
        if _passa_em_miller_rabin(parte):
            fatores.append(parte)
        else:
            divisor = _procurar_divisor(parte)
            pendentes.append(divisor)
            pendentes.append(parte // divisor)
    return sorted(fatores)
