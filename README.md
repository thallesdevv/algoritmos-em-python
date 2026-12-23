# Algoritmos em Python

Coleção de algoritmos clássicos em Python puro, sem dependências, cada um com
explicação, complexidade e testes.

## Visualizador

**[Abrir o visualizador](https://thallesdevv.github.io/algoritmos-em-python/visualizador/)**

Mostra sete ordenações, cinco buscas e a árvore binária de busca em ação. Dá
para comparar todos juntos ou seguir um deles passo a passo, com o código e a
explicação de cada linha.

As animações não são uma reimplementação: os algoritmos deste repositório são
executados de verdade, e cada linha é gravada com `sys.settrace`.

| Arquivo | Para que serve |
|---|---|
| [gerar_dados.py](visualizador/gerar_dados.py) | Executa os algoritmos e grava `dados.js` |
| [explicacoes.py](visualizador/explicacoes.py) | Textos que explicam cada linha |
| [index.html](visualizador/index.html), [estilo.css](visualizador/estilo.css), [app.js](visualizador/app.js) | A página |

Depois de mudar um algoritmo ou um texto, gere os dados de novo:

```bash
python -m visualizador.gerar_dados
```

## Algoritmos

| Algoritmo | Arquivo | Categoria |
|---|---|---|
| Busca binária | [algoritmos/busca_binaria.py](algoritmos/busca_binaria.py) | Busca |
| Busca linear | [algoritmos/busca_linear.py](algoritmos/busca_linear.py) | Busca |
| Busca ternária | [algoritmos/busca_ternaria.py](algoritmos/busca_ternaria.py) | Busca |
| Busca por interpolação | [algoritmos/busca_por_interpolacao.py](algoritmos/busca_por_interpolacao.py) | Busca |
| Busca exponencial | [algoritmos/busca_exponencial.py](algoritmos/busca_exponencial.py) | Busca |
| Bubble sort | [algoritmos/bubble_sort.py](algoritmos/bubble_sort.py) | Ordenação |
| Insertion sort | [algoritmos/insertion_sort.py](algoritmos/insertion_sort.py) | Ordenação |
| Selection sort | [algoritmos/selection_sort.py](algoritmos/selection_sort.py) | Ordenação |
| Merge sort | [algoritmos/merge_sort.py](algoritmos/merge_sort.py) | Ordenação |
| Quick sort | [algoritmos/quick_sort.py](algoritmos/quick_sort.py) | Ordenação |
| Heap sort | [algoritmos/heap_sort.py](algoritmos/heap_sort.py) | Ordenação |
| Counting sort | [algoritmos/counting_sort.py](algoritmos/counting_sort.py) | Ordenação |
| Radix sort | [algoritmos/radix_sort.py](algoritmos/radix_sort.py) | Ordenação |
| Shell sort | [algoritmos/shell_sort.py](algoritmos/shell_sort.py) | Ordenação |
| Bucket sort | [algoritmos/bucket_sort.py](algoritmos/bucket_sort.py) | Ordenação |
| MDC pelo algoritmo de Euclides | [algoritmos/mdc_euclides.py](algoritmos/mdc_euclides.py) | Matemática |
| MMC | [algoritmos/mmc.py](algoritmos/mmc.py) | Matemática |
| Crivo de Eratóstenes | [algoritmos/crivo_de_eratostenes.py](algoritmos/crivo_de_eratostenes.py) | Matemática |
| Teste de primalidade | [algoritmos/eh_primo.py](algoritmos/eh_primo.py) | Matemática |
| Fatorial (iterativo e recursivo) | [algoritmos/fatorial.py](algoritmos/fatorial.py) | Matemática |
| Fibonacci com memoização | [algoritmos/fibonacci.py](algoritmos/fibonacci.py) | Matemática |
| Exponenciação rápida | [algoritmos/potencia_rapida.py](algoritmos/potencia_rapida.py) | Matemática |
| Números perfeitos | [algoritmos/numeros_perfeitos.py](algoritmos/numeros_perfeitos.py) | Matemática |
| Conversão entre bases numéricas | [algoritmos/conversao_de_base.py](algoritmos/conversao_de_base.py) | Matemática |
| Raiz quadrada pelo método de Newton | [algoritmos/raiz_quadrada_newton.py](algoritmos/raiz_quadrada_newton.py) | Matemática |
| Coeficiente binomial | [algoritmos/coeficiente_binomial.py](algoritmos/coeficiente_binomial.py) | Matemática |
| Verificação de palíndromo | [algoritmos/palindromo.py](algoritmos/palindromo.py) | Strings |
| Verificação de anagrama | [algoritmos/anagrama.py](algoritmos/anagrama.py) | Strings |
| Cifra de César | [algoritmos/cifra_de_cesar.py](algoritmos/cifra_de_cesar.py) | Strings |
| Busca de padrão KMP | [algoritmos/kmp.py](algoritmos/kmp.py) | Strings |
| Busca de padrão Rabin-Karp | [algoritmos/rabin_karp.py](algoritmos/rabin_karp.py) | Strings |
| Distância de Levenshtein | [algoritmos/distancia_levenshtein.py](algoritmos/distancia_levenshtein.py) | Strings |
| Maior prefixo comum | [algoritmos/maior_prefixo_comum.py](algoritmos/maior_prefixo_comum.py) | Strings |
| Compressão RLE | [algoritmos/compressao_rle.py](algoritmos/compressao_rle.py) | Strings |
| Conversão de/para números romanos | [algoritmos/numeros_romanos.py](algoritmos/numeros_romanos.py) | Strings |
| Validação de parênteses balanceados | [algoritmos/validacao_parenteses.py](algoritmos/validacao_parenteses.py) | Strings |
| Pilha | [algoritmos/pilha.py](algoritmos/pilha.py) | Estruturas de dados |
| Fila | [algoritmos/fila.py](algoritmos/fila.py) | Estruturas de dados |
| Lista ligada | [algoritmos/lista_ligada.py](algoritmos/lista_ligada.py) | Estruturas de dados |
| Árvore binária de busca | [algoritmos/arvore_binaria_busca.py](algoritmos/arvore_binaria_busca.py) | Estruturas de dados |
| Heap mínimo | [algoritmos/heap_minimo.py](algoritmos/heap_minimo.py) | Estruturas de dados |
| Union-Find | [algoritmos/union_find.py](algoritmos/union_find.py) | Estruturas de dados |
| Trie | [algoritmos/trie.py](algoritmos/trie.py) | Estruturas de dados |
| Cache LRU | [algoritmos/lru_cache.py](algoritmos/lru_cache.py) | Estruturas de dados |

Os próximos estão no [ROADMAP.md](ROADMAP.md).

## Rodando os testes

Requer Python 3.10 ou mais recente.

```bash
python -m unittest discover -s testes -t .
```
