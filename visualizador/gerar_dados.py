"""Grava a execução real dos algoritmos para o visualizador.

Nada aqui reimplementa um algoritmo: as funções de ``algoritmos/`` rodam de
verdade, observadas por ``sys.settrace``. Antes de cada linha executada é
guardado um passo com o número da linha, as variáveis e o que mudou nos dados.
O resultado vai para ``dados.js``, que a página lê sem precisar de servidor.

Para gerar de novo depois de mudar um algoritmo:

    python -m visualizador.gerar_dados
"""

import ast
import importlib
import json
import random
import re
import sys
from collections.abc import Callable
from pathlib import Path
from types import FrameType, ModuleType
from typing import Any

from visualizador.explicacoes import LICOES, PASSOS, SOBRE

DESTINO = Path(__file__).with_name("dados.js")

# Para cada função observada, as variáveis exibidas. O "@" marca as que são
# posições da lista e por isso viram marcadores embaixo das barras.
ORDENACAO = {
    "bubble_sort": ("Bubble sort", {"bubble_sort": ["passada", "@i", "houve_troca"]}),
    "selection_sort": ("Selection sort", {"selection_sort": ["@i", "@j", "@escolhido"]}),
    "insertion_sort": ("Insertion sort", {"insertion_sort": ["@i", "@j", "chave"]}),
    "shell_sort": ("Shell sort", {"shell_sort": ["gap", "@i", "@j", "chave"]}),
    "heap_sort": (
        "Heap sort",
        {
            "afundar": ["@raiz", "@escolhido", "tamanho"],
            "construir_heap": ["@raiz"],
            "heap_sort": ["@fim"],
        },
    ),
    "quick_sort": (
        "Quick sort",
        {
            "particionar": ["pivo", "@menor", "@atual", "@maior"],
            "_ordenar": ["@inicio", "@fim"],
            "quick_sort": [],
        },
    ),
    "merge_sort": (
        "Merge sort",
        {"intercalar": ["@i", "@j"], "_ordenar": ["@meio"], "merge_sort": []},
    ),
}
BUSCA = {
    "busca_linear": ("Busca linear", ["@indice"]),
    "busca_exponencial": (
        "Busca exponencial",
        ["@limite", "@inicio", "@meio", "@fim"],
    ),
    "busca_ternaria": ("Busca ternária", ["@inicio", "@meio1", "@meio2", "@fim"]),
    "busca_binaria": ("Busca binária", ["@inicio", "@meio", "@fim"]),
    "busca_por_interpolacao": (
        "Busca por interpolação",
        ["@inicio", "@posicao", "@fim"],
    ),
}


class Numero(int):
    """Inteiro que conta comparações e anota quem foi comparado."""

    comparacoes = 0
    comparados: list[object] = []

    def _contar(nome: str) -> Callable[[int, object], bool]:  # noqa: N805
        original = getattr(int, nome)

        def comparar(self: int, outro: object) -> bool:
            Numero.comparacoes += 1
            Numero.comparados += (self, outro)
            return original(self, outro)

        return comparar

    __lt__ = _contar("__lt__")
    __gt__ = _contar("__gt__")
    __eq__ = _contar("__eq__")
    __hash__ = int.__hash__


class ListaObservada(list):
    """Lista que anota cada posição lida."""

    def __init__(self, itens: list[int]) -> None:
        super().__init__(itens)
        self.leituras: list[int] = []

    def __getitem__(self, indice: Any) -> Any:
        self.leituras.append(indice)
        return super().__getitem__(indice)


def _observar(
    modulo: ModuleType,
    funcoes: dict[str, list[str]],
    ao_executar: Callable[[FrameType], None],
    executar: Callable[[], Any],
    ao_chamar: Callable[[FrameType], None] = lambda quadro: None,
) -> Any:
    """Roda ``executar`` avisando cada linha executada nas ``funcoes``."""

    def rastrear(quadro: FrameType, evento: str, _: Any) -> Any:
        codigo = quadro.f_code
        if codigo.co_filename != modulo.__file__ or codigo.co_name not in funcoes:
            return None
        if evento == "call":
            ao_chamar(quadro)
        elif evento == "line":
            ao_executar(quadro)
        return rastrear

    anterior = sys.gettrace()
    sys.settrace(rastrear)
    try:
        return executar()
    finally:
        sys.settrace(anterior)


def _codigo(modulo: ModuleType, funcoes: dict[str, list[str]]) -> list[dict[str, Any]]:
    """Trechos do código-fonte das ``funcoes``, sem as docstrings."""
    fonte = Path(modulo.__file__).read_text(encoding="utf-8")
    linhas = fonte.splitlines()
    trechos = []
    for no in ast.walk(ast.parse(fonte)):
        if not isinstance(no, ast.FunctionDef) or no.name not in funcoes:
            continue
        pular: set[int] = set()
        if ast.get_docstring(no):
            pular = set(range(no.body[0].lineno, no.body[0].end_lineno + 1))
        trechos.append(
            {
                "nome": no.name,
                "inicio": no.lineno,
                "fim": no.end_lineno,
                "variaveis": funcoes[no.name],
                "linhas": [
                    [n, linhas[n - 1]]
                    for n in range(no.lineno, no.end_lineno + 1)
                    if n not in pular
                ],
            }
        )
    return sorted(trechos, key=lambda trecho: trecho["inicio"])


def _valores(quadro: FrameType, nomes: list[str]) -> list[Any]:
    locais = quadro.f_locals
    valores = []
    for nome in nomes:
        valor = locais.get(nome.lstrip("@"))
        valores.append(int(valor) if isinstance(valor, int) else None)
    return valores


class Narrador:
    """Escolhe a frase de cada passo, já com os valores do momento."""

    def __init__(self, modulo: ModuleType, funcoes: dict[str, list[str]]) -> None:
        self.textos: list[str] = []
        self._indices: dict[str, int] = {}
        self._frases: dict[int, Any] = {}
        nome = modulo.__name__.rsplit(".", 1)[-1]
        vistas: dict[str, int] = {}
        for trecho in _codigo(modulo, funcoes):
            for numero, linha in trecho["linhas"]:
                chave = linha.strip()
                frase = PASSOS[nome].get(chave)
                if frase is None:
                    continue
                if isinstance(frase, list):
                    vez = vistas.get(chave, 0)
                    vistas[chave] = vez + 1
                    frase = frase[vez]
                self._frases[numero] = compile(f'f"""{frase}"""', chave, "eval")

    def narrar(self, quadro: FrameType) -> int:
        """Devolve a posição da frase em ``textos``."""
        if quadro.f_lineno not in self._frases:
            raise LookupError(
                f"falta explicar a linha {quadro.f_lineno} de "
                f"{quadro.f_code.co_filename} em explicacoes.py"
            )
        # Montar a frase não pode contar como trabalho do algoritmo.
        comparacoes, comparados = Numero.comparacoes, len(Numero.comparados)
        texto = eval(self._frases[quadro.f_lineno], dict(quadro.f_locals))
        Numero.comparacoes = comparacoes
        del Numero.comparados[comparados:]
        if texto not in self._indices:
            self._indices[texto] = len(self.textos)
            self.textos.append(texto)
        return self._indices[texto]


def _anotar_comparados(passos: list[list[Any]], exibida: list[int]) -> None:
    """Guarda no último passo as posições que a linha dele comparou."""
    if passos and Numero.comparados:
        # Compara por identidade, porque a lista pode ter números repetidos.
        lugares = {id(item): i for i, item in reversed(list(enumerate(exibida)))}
        passos[-1][5] = sorted(
            {lugares[id(n)] for n in Numero.comparados if id(n) in lugares}
        )
    Numero.comparados.clear()


def _trecho(inicio: int | None, fim: int | None) -> list[int] | None:
    """Pontas do trecho em uso, ou ``None`` se não houver um."""
    if inicio is None or fim is None or inicio > fim:
        return None
    return [inicio, fim]


def gravar_ordenacao(nome: str, itens: list[int]) -> dict[str, Any]:
    """Executa a ordenação ``nome`` e devolve os passos gravados.

    Cada passo é ``[linha, valores, mudancas, comparacoes, texto, comparados,
    trecho]``: ``mudancas`` lista os pares ``[posicao, novo_valor]``, ``texto``
    é a posição da explicação em ``textos``, ``comparados`` são as posições que
    a linha compara e ``trecho``, as pontas da parte da lista em uso.
    """
    modulo = importlib.import_module(f"algoritmos.{nome}")
    funcoes = ORDENACAO[nome][1]
    narrador = Narrador(modulo, funcoes)
    entrada = [Numero(v) for v in itens]
    exibida: list[int] = list(entrada)
    passos: list[list[Any]] = []
    lista: list[int] | None = None
    deslocamentos: dict[FrameType, int] = {}

    def ao_chamar(quadro: FrameType) -> None:
        # O merge sort trabalha em cópias; aqui se descobre onde cada fatia
        # fica na lista completa.
        if nome != "merge_sort" or quadro.f_code.co_name == "merge_sort":
            return
        pai = quadro.f_back
        inicio = deslocamentos.get(pai, 0)
        if quadro.f_code.co_name == "_ordenar" and "esquerda" in pai.f_locals:
            inicio += pai.f_locals["meio"]
        deslocamentos[quadro] = inicio

    def ao_executar(quadro: FrameType) -> None:
        nonlocal lista
        _anotar_comparados(passos, exibida)
        locais = quadro.f_locals
        funcao = quadro.f_code.co_name
        valores = _valores(quadro, funcoes[funcao])
        atual = list(exibida)
        trecho = _trecho(locais.get("inicio"), locais.get("fim"))
        if nome == "merge_sort":
            inicio = deslocamentos.get(quadro, 0)
            if funcao == "_ordenar":
                trecho = _trecho(inicio, inicio + len(locais["itens"]) - 1)
            if funcao == "_ordenar" and valores[0] is not None:
                valores[0] = [valores[0], inicio + valores[0]]
            if funcao == "intercalar" and "j" in locais:
                esquerda, direita = locais["esquerda"], locais["direita"]
                pronto, i, j = locais["resultado"], locais["i"], locais["j"]
                total_i, total_j = len(esquerda), len(direita)
                trecho = _trecho(inicio, inicio + total_i + total_j - 1)
                if i < total_i and j < total_j and len(pronto) > i + j:
                    # O item já foi copiado, mas o índice ainda não andou.
                    if locais["pega_direita"]:
                        j += 1
                    else:
                        i += 1
                # Já intercalados, seguidos do que falta de cada metade.
                juntos = list(pronto)
                if len(pronto) == i + j:
                    juntos += esquerda[i:]
                if len(pronto) <= total_i + j:
                    juntos += direita[j:]
                atual[inicio : inicio + len(juntos)] = juntos
                topo = inicio + i + j
                valores = [
                    [locais["i"], topo if i < total_i else -1],
                    [locais["j"], topo + total_i - i if j < total_j else -1],
                ]
        else:
            if lista is None:
                lista = locais.get("resultado")
            if lista is not None:
                atual = list(lista)
        mudancas = [
            [i, int(novo)]
            for i, (velho, novo) in enumerate(zip(exibida, atual))
            if int(velho) != int(novo)
        ]
        exibida[:] = atual
        total, texto = Numero.comparacoes, narrador.narrar(quadro)
        passos.append([quadro.f_lineno, valores, mudancas, total, texto, [], trecho])

    Numero.comparacoes = 0
    Numero.comparados.clear()
    funcao = getattr(modulo, nome)
    saida = _observar(
        modulo, funcoes, ao_executar, lambda: funcao(entrada), ao_chamar
    )
    return {
        "entrada": itens,
        "passos": passos,
        "textos": narrador.textos,
        "resultado": [int(v) for v in saida],
    }


def gravar_busca(nome: str, itens: list[int], alvo: int) -> dict[str, Any]:
    """Executa a busca ``nome``; ``mudancas`` traz as posições lidas."""
    modulo = importlib.import_module(f"algoritmos.{nome}")
    funcoes = {nome: BUSCA[nome][1]}
    narrador = Narrador(modulo, funcoes)
    lista = ListaObservada(itens)
    passos: list[list[Any]] = []
    vistas = 0

    def ao_executar(quadro: FrameType) -> None:
        nonlocal vistas
        lidas = lista.leituras[vistas:]
        vistas = len(lista.leituras)
        texto = narrador.narrar(quadro)
        del lista.leituras[vistas:]
        valores = _valores(quadro, funcoes[nome])
        locais = quadro.f_locals
        trecho = _trecho(locais.get("inicio"), locais.get("fim"))
        passos.append([quadro.f_lineno, valores, lidas, vistas, texto, [], trecho])

    funcao = getattr(modulo, nome)
    saida = _observar(modulo, funcoes, ao_executar, lambda: funcao(lista, alvo))
    return {
        "entrada": itens,
        "alvo": alvo,
        "passos": passos,
        "textos": narrador.textos,
        "resultado": saida,
    }


FUNCOES_ARVORE = {"inserir": ["valor", "pai", "atual", "a_esquerda"], "_religar": []}


def gravar_arvore(itens: list[int]) -> dict[str, Any]:
    """Insere ``itens``; ``mudancas`` traz ``[valor, pai, a_esquerda]``."""
    modulo = importlib.import_module("algoritmos.arvore_binaria_busca")
    narrador = Narrador(modulo, FUNCOES_ARVORE)
    arvore = modulo.ArvoreBinariaBusca()
    passos: list[list[Any]] = []
    conhecidos: set[int] = set()

    def novos() -> list[list[Any]]:
        achados = []
        pilha = [(arvore._raiz, None, False)]
        while pilha:
            no, pai, a_esquerda = pilha.pop()
            if no is None:
                continue
            valor = int(no.valor)
            if valor not in conhecidos:
                conhecidos.add(valor)
                achados.append([valor, pai, a_esquerda])
            pilha += [(no.esquerda, valor, True), (no.direita, valor, False)]
        return achados

    def ao_executar(quadro: FrameType) -> None:
        # Percorrer a árvore não compara valores, então não altera a contagem.
        valores = []
        for nome in FUNCOES_ARVORE[quadro.f_code.co_name]:
            valor = quadro.f_locals.get(nome)
            valor = getattr(valor, "valor", valor)
            valores.append(int(valor) if isinstance(valor, int) else None)
        total = Numero.comparacoes
        passos.append(
            [quadro.f_lineno, valores, novos(), total, narrador.narrar(quadro)]
        )

    def executar() -> None:
        for item in itens:
            arvore.inserir(Numero(item))

    Numero.comparacoes = 0
    _observar(modulo, FUNCOES_ARVORE, ao_executar, executar)
    return {
        "entrada": itens,
        "passos": passos,
        "textos": narrador.textos,
        "resultado": arvore.altura(),
    }


def _entradas() -> dict[str, list[int]]:
    gerador = random.Random(7)
    aleatoria = gerador.sample(range(1, 25), 24)
    quase = list(range(1, 25))
    for i in (3, 10, 18):
        quase[i], quase[i + 2] = quase[i + 2], quase[i]
    return {
        "Embaralhada": aleatoria,
        "Quase ordenada": quase,
        "Invertida": list(range(24, 0, -1)),
        "Muitos repetidos": [gerador.choice((6, 12, 18, 24)) for _ in range(24)],
    }


def _licoes(grupo: str, algoritmos: list[dict[str, Any]]) -> dict[str, str]:
    """Conclusões de cada caso, com os totais medidos na execução."""
    totais = {
        caso: {a["id"]: a["casos"][caso]["passos"][-1][3] for a in algoritmos}
        for caso in LICOES[grupo]
    }
    return {
        caso: re.sub(
            r"\{t\[(.*?)\]\[(.*?)\]\}", lambda m: str(totais[m[1]][m[2]]), texto
        )
        for caso, texto in LICOES[grupo].items()
    }


def gerar() -> dict[str, Any]:
    """Monta todos os dados da página."""
    ordenacao = []
    for nome, (titulo, funcoes) in ORDENACAO.items():
        modulo = importlib.import_module(f"algoritmos.{nome}")
        ordenacao.append(
            {
                "id": nome,
                "titulo": titulo,
                "arquivo": f"algoritmos/{nome}.py",
                "sobre": SOBRE[nome],
                "codigo": _codigo(modulo, funcoes),
                "casos": {
                    caso: gravar_ordenacao(nome, itens)
                    for caso, itens in _entradas().items()
                },
            }
        )

    gerador = random.Random(3)
    valores = sorted(gerador.sample(range(1, 100), 32))
    ausente = next(v for v in range(valores[20], 100) if v not in valores)
    alvos = {
        "Perto do fim": valores[27],
        "No meio": valores[14],
        "No começo": valores[1],
        "Não existe": ausente,
    }
    busca = []
    for nome, (titulo, variaveis) in BUSCA.items():
        modulo = importlib.import_module(f"algoritmos.{nome}")
        busca.append(
            {
                "id": nome,
                "titulo": titulo,
                "arquivo": f"algoritmos/{nome}.py",
                "sobre": SOBRE[nome],
                "codigo": _codigo(modulo, {nome: variaveis}),
                "casos": {
                    caso: gravar_busca(nome, valores, alvo)
                    for caso, alvo in alvos.items()
                },
            }
        )

    modulo = importlib.import_module("algoritmos.arvore_binaria_busca")
    ordens = {
        "equilibrada": ("Ordem equilibrada", [8, 4, 11, 2, 6, 10, 12, 1, 3, 5, 7, 9]),
        "embaralhada": ("Ordem embaralhada", random.Random(5).sample(range(1, 13), 12)),
        "crescente": ("Ordem crescente", list(range(1, 13))),
    }
    arvore = [
        {
            "id": chave,
            "titulo": titulo,
            "arquivo": "algoritmos/arvore_binaria_busca.py",
            "sobre": SOBRE["arvore_binaria_busca"],
            "codigo": _codigo(modulo, FUNCOES_ARVORE),
            "casos": {"": gravar_arvore(itens)},
        }
        for chave, (titulo, itens) in ordens.items()
    ]
    grupos = {"ordenacao": ordenacao, "busca": busca, "arvore": arvore}
    return {
        nome: {"licoes": _licoes(nome, algoritmos), "algoritmos": algoritmos}
        for nome, algoritmos in grupos.items()
    }


def conteudo() -> str:
    """Texto completo de ``dados.js``."""
    dados = json.dumps(gerar(), ensure_ascii=False, separators=(",", ":"))
    return (
        "// Gerado por visualizador/gerar_dados.py. Não edite à mão.\n"
        f"window.DADOS={dados};\n"
    )


if __name__ == "__main__":
    DESTINO.write_text(conteudo(), encoding="utf-8", newline="\n")
    print(f"{DESTINO.name}: {DESTINO.stat().st_size // 1024} KB")
