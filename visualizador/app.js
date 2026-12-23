"use strict";

const $ = id => document.getElementById(id);
const REPOSITORIO = "https://github.com/thallesdevv/algoritmos-em-python/blob/main/";
const COMPARACOES = ["comparação", "comparações"];
const GRUPOS = {
  ordenacao: {
    titulo: "Sete ordenações, a mesma lista",
    resumo: "Todas avançam uma comparação por vez. Clique em uma para ver o código passo a passo.",
    legenda: "Quanto maior o número, mais alta e amarela a barra. O contorno marca os números comparados ou trocados. As claras estão fora do trecho em uso.",
    unidade: COMPARACOES, caso: "Lista", colunas: 4, velocidade: 62,
  },
  busca: {
    titulo: "Cinco buscas pelo mesmo número",
    resumo: "Todas avançam uma leitura por vez. Clique em uma para ver o código passo a passo.",
    legenda: "A lista tem 32 números em ordem. Só ganham cor as posições que a busca leu. O contorno mostra a última leitura e, no fim, o número encontrado.",
    unidade: ["leitura", "leituras"], caso: "Procurar", colunas: 3, velocidade: 15,
  },
  arvore: {
    titulo: "Doze números, três árvores",
    resumo: "A ordem de chegada decide o formato. Clique em uma para ver o código passo a passo.",
    legenda: "Menores vão para a esquerda, maiores para a direita. O contorno marca o número que está sendo comparado com o que acabou de chegar.",
    unidade: COMPARACOES, caso: "", colunas: 3, velocidade: 45,
  },
};

const semMovimento = matchMedia("(prefers-reduced-motion: reduce)").matches;
let grupo, algoritmo, caso;
let quadros = [], cena = null;
let posicao = 0, fim = 0, tocando = false, acumulado = 0, anterior = 0;

const plural = (n, [um, varios]) => `${n} ${n === 1 ? um : varios}`;

// Índigo, magenta e amarelo: a lista ordenada vira um degradê contínuo.
function cor(t) {
  const pontos = [[52, 28, 128], [190, 38, 118], [255, 201, 61]];
  const p = Math.min(Math.max(t, 0), .9999) * 2, k = Math.floor(p), f = p - k;
  return `rgb(${pontos[k].map((c, i) => Math.round(c + (pontos[k + 1][i] - c) * f))})`;
}

/* Cena: desenha uma gravação em um palco, em qualquer passo. */

function criarCena(palco, tipo, gravacao) {
  const { entrada, passos } = gravacao;
  const maximo = Math.max(...entrada);
  let atual, itens, destaques, trecho, lidas, nos;

  palco.replaceChildren();
  const barras = tipo === "arvore" ? [] : entrada.map(() => {
    const barra = document.createElement("span");
    barra.className = "barra";
    palco.append(barra);
    return barra;
  });

  function zerar() {
    atual = -1; itens = [...entrada]; destaques = []; trecho = null; lidas = new Set(); nos = new Map();
  }

  function aplicar([, , mudancas, , , comparados, parte]) {
    trecho = parte;
    if (tipo === "ordenacao") {
      if (mudancas.length) destaques = mudancas.map(([i]) => i);
      for (const [i, valor] of mudancas) itens[i] = valor;
      if (comparados.length) destaques = comparados;
    } else if (tipo === "busca") {
      if (mudancas.length) destaques = mudancas;
      mudancas.forEach(i => lidas.add(i));
    } else {
      for (const [valor, pai] of mudancas) {
        nos.set(valor, { pai, nivel: pai === null ? 0 : nos.get(pai).nivel + 1 });
      }
    }
  }

  function desenharBarras() {
    const acabou = atual === passos.length - 1;
    if (acabou) {
      trecho = null;
      destaques = tipo === "busca" ? [gravacao.resultado] : [];
    }
    barras.forEach((barra, i) => {
      barra.style.height = `${8 + 92 * itens[i] / maximo}%`;
      barra.style.background = cor((itens[i] - 1) / (maximo - 1));
      barra.classList.toggle("apagada", tipo === "busca" && !lidas.has(i));
      barra.classList.toggle("destaque", destaques.includes(i));
      barra.classList.toggle("fora", trecho !== null && (i < trecho[0] || i > trecho[1]));
    });
  }

  function desenharArvore() {
    const largura = 480, altura = 300, raio = 18;
    const niveis = Math.max(6, gravacao.resultado);
    const x = v => 21 + (v - 1) * (largura - 42) / (maximo - 1);
    const y = v => 21 + nos.get(v).nivel * (altura - 42) / (niveis - 1);
    const visitado = passos[atual][1][2];
    let linhas = "", circulos = "";
    for (const [v, { pai }] of nos) {
      const t = (v - 1) / (maximo - 1);
      if (pai !== null) linhas += `<line x1="${x(v)}" y1="${y(v)}" x2="${x(pai)}" y2="${y(pai)}" stroke="#5d5488" stroke-width="2"/>`;
      circulos += `<circle cx="${x(v)}" cy="${y(v)}" r="${raio}" fill="${cor(t)}"${v === visitado ? ' stroke="#21164f" stroke-width="4"' : ""}/>`
        + `<text x="${x(v)}" y="${y(v)}" fill="${t > .68 ? "#21164f" : "#fff"}">${v}</text>`;
    }
    palco.innerHTML = `<svg viewBox="0 0 ${largura} ${altura}" role="img" aria-label="Árvore com ${nos.size} números">${linhas}${circulos}</svg>`;
  }

  function ir(n) {
    if (n < atual) zerar();
    while (atual < n) aplicar(passos[++atual]);
    if (tipo === "arvore") desenharArvore(); else desenharBarras();
  }

  // Vai ao último passo com no máximo n comparações (ou leituras) feitas.
  function irAteContagem(n) {
    let alvo = atual >= 0 && passos[atual][3] <= n ? atual : 0;
    while (alvo + 1 < passos.length && passos[alvo + 1][3] <= n) alvo++;
    ir(alvo);
  }

  zerar();
  return { ir, irAteContagem, passos, gravacao, total: passos.at(-1)[3] };
}

function conclusao({ gravacao, total }) {
  const contagem = plural(total, GRUPOS[grupo].unidade);
  if (grupo === "arvore") return `${gravacao.resultado} níveis, ${contagem}`;
  if (grupo === "busca" && gravacao.resultado < 0) return `Não existe: ${contagem}`;
  return contagem;
}

/* Todos juntos */

function montarTodos() {
  const { algoritmos, licoes } = DADOS[grupo];
  const grade = $("grade");
  grade.replaceChildren();
  grade.style.setProperty("--colunas", GRUPOS[grupo].colunas);
  grade.classList.toggle("arvores", grupo === "arvore");
  quadros = algoritmos.map(a => {
    const quadro = document.createElement("button");
    quadro.className = "quadro";
    quadro.innerHTML = `<span class="nome">${a.titulo}</span><span class="total"></span><span class="palco"></span>`;
    quadro.onclick = () => { location.hash = `${grupo}/${a.id}`; };
    grade.append(quadro);
    return { total: quadro.children[1], cena: criarCena(quadro.children[2], grupo, a.casos[caso]) };
  });
  const relogio = document.createElement("div");
  relogio.className = "relogio";
  relogio.innerHTML = '<strong id="relogio"></strong><span id="unidade"></span>';
  grade.append(relogio);
  $("licao").textContent = licoes[caso];
  $("legenda").textContent = GRUPOS[grupo].legenda;
  fim = Math.max(...quadros.map(q => q.cena.total));
}

function mostrarTodos() {
  for (const { total, cena: c } of quadros) {
    c.irAteContagem(posicao);
    total.parentElement.classList.toggle("pronto", posicao >= c.total);
    total.textContent = posicao >= c.total ? conclusao(c) : "";
  }
  $("relogio").textContent = posicao;
  $("unidade").textContent = GRUPOS[grupo].unidade[posicao === 1 ? 0 : 1];
}

/* Um algoritmo */

function montarUm() {
  const { codigo, arquivo, sobre } = algoritmo;
  cena = criarCena($("palco"), grupo, algoritmo.casos[caso]);
  fim = cena.passos.length - 1;
  $("codigo").replaceChildren(...codigo.map(funcao => {
    const bloco = document.createElement("div");
    bloco.className = "funcao";
    for (const [numero, texto] of funcao.linhas) {
      const linha = document.createElement("span"), margem = document.createElement("i");
      linha.className = "linha";
      linha.dataset.numero = margem.textContent = numero;
      linha.append(margem, texto || " ");
      bloco.append(linha);
    }
    return bloco;
  }));
  $("arquivo").textContent = arquivo;
  $("arquivo").href = REPOSITORIO + arquivo;
  const [melhor, medio, pior] = sobre.tempo;
  $("custo").innerHTML = [["Melhor caso", melhor], ["Caso médio", medio], ["Pior caso", pior], ["Memória", sobre.memoria]]
    .map(([nome, valor]) => `<div><dt>${nome}</dt><dd>${valor}</dd></div>`).join("");
  $("nota").textContent = ["n é a quantidade de itens.", sobre.nota].filter(Boolean).join(" ");
  $("marcadores").hidden = grupo === "arvore";
}

function valorLegivel(nome, valor) {
  if (valor === null) return ["pai", "atual"].includes(nome) ? "None" : "?";
  if (["houve_troca", "a_esquerda"].includes(nome)) return valor ? "True" : "False";
  return valor;
}

function mostrarUm() {
  cena.ir(posicao);
  const [linha, valores, , contagem, texto] = cena.passos[posicao];
  const { entrada, alvo, textos } = cena.gravacao;
  const { variaveis } = algoritmo.codigo.find(f => linha >= f.inicio && linha <= f.fim);

  // "@" marca as variáveis que são posições; no merge sort, o valor vem com o
  // lugar correspondente na lista completa.
  const lidas = variaveis.map((nome, k) => {
    const [valor, lugar] = Array.isArray(valores[k]) ? valores[k] : [valores[k], valores[k]];
    return { nome: nome.replace("@", ""), valor, lugar: nome[0] === "@" ? lugar : null };
  }).filter(v => v.valor !== null || grupo === "arvore");

  $("explicacao").textContent = textos[texto];
  $("variaveis").innerHTML = (alvo === undefined ? "" : `<span>alvo = <b>${alvo}</b></span>`)
    + lidas.map(({ nome, valor }) => `<span>${nome} = <b>${valorLegivel(nome, valor)}</b></span>`).join("");
  $("contagem").textContent = posicao === fim ? `Total: ${conclusao(cena)}` : `${plural(contagem, GRUPOS[grupo].unidade)} até aqui`;
  desenharMarcadores(lidas.filter(v => v.lugar !== null && v.lugar >= 0 && v.lugar < entrada.length), entrada.length);

  for (const l of document.querySelectorAll(".linha")) l.classList.toggle("ativa", +l.dataset.numero === linha);
  manterVisivel(document.querySelector(".linha.ativa"));
}

function desenharMarcadores(marcadores, quantidade) {
  $("marcadores").innerHTML = marcadores
    .map(({ nome, lugar }) => `<span class="marcador" style="left:${(lugar + .5) / quantidade * 100}%">${nome}</span>`).join("");
  // Nomes que se encostariam descem uma linha.
  const postos = [];
  for (const m of $("marcadores").children) {
    const { left, right } = m.getBoundingClientRect();
    let andar = 0;
    while (postos.some(p => p.andar === andar && left < p.right + 4 && right > p.left - 4)) andar++;
    m.style.top = `${andar * 1.1}rem`;
    postos.push({ andar, left, right });
  }
}

// Rola só o código, nunca a página.
function manterVisivel(linha) {
  const area = $("codigo"), topo = linha.getBoundingClientRect().top - area.getBoundingClientRect().top;
  if (topo < 0 || topo > area.clientHeight - 40) area.scrollTop += topo - area.clientHeight / 2;
}

/* Reprodução */

function mostrar() {
  if (algoritmo) mostrarUm(); else mostrarTodos();
  $("tempo").value = posicao;
  $("tocar").textContent = tocando ? "Pausar" : posicao >= fim ? "Repetir" : "Iniciar";
  // Leitores de tela só ouvem a explicação quando a pessoa avança à mão.
  $("explicacao").setAttribute("aria-live", tocando ? "off" : "polite");
}

function passosPorSegundo() {
  const v = $("velocidade").value / 100;
  return algoritmo ? .5 * 160 ** v : 2 * 40 ** v;
}

function animar(agora) {
  if (!tocando) return;
  acumulado += Math.min(agora - anterior, 200) / 1000 * passosPorSegundo();
  anterior = agora;
  const andar = Math.floor(acumulado);
  if (andar) {
    acumulado -= andar;
    posicao = Math.min(posicao + andar, fim);
    if (posicao === fim) tocando = false;
    mostrar();
  }
  requestAnimationFrame(animar);
}

function tocar() {
  if (posicao >= fim) posicao = 0;
  const parado = !tocando;
  tocando = true; acumulado = 0; anterior = performance.now();
  mostrar();
  if (parado) requestAnimationFrame(animar);
}

function irPara(n) {
  tocando = false;
  posicao = Math.min(Math.max(n, 0), fim);
  mostrar();
}

function montar() {
  if (algoritmo) montarUm(); else montarTodos();
  $("tempo").max = fim;
  irPara(0);
  // A comparação começa sozinha; o passo a passo espera a pessoa.
  if (!algoritmo && !semMovimento) tocar();
}

function navegar() {
  const [nome, id] = location.hash.slice(1).split("/");
  const novo = GRUPOS[nome] ? nome : "ordenacao";
  const { algoritmos } = DADOS[novo];
  if (novo !== grupo) {
    grupo = novo;
    const casos = Object.keys(algoritmos[0].casos);
    caso = casos[0];
    $("caso").replaceChildren(...casos.map(c => new Option(c, c)));
    $("nome-caso").textContent = GRUPOS[grupo].caso;
    $("rotulo-caso").hidden = casos.length < 2;
  }
  algoritmo = algoritmos.find(a => a.id === id) ?? null;
  $("titulo").textContent = (algoritmo ?? GRUPOS[grupo]).titulo;
  $("resumo").textContent = algoritmo ? algoritmo.sobre.ideia : GRUPOS[grupo].resumo;
  $("algoritmos").innerHTML = [{ titulo: "Todos juntos" }, ...algoritmos].map(a => {
    const destino = a.id ? `${grupo}/${a.id}` : grupo;
    return `<a href="#${destino}"${a.id === algoritmo?.id ? ' aria-current="page"' : ""}>${a.titulo}</a>`;
  }).join("");
  // No celular a lista rola de lado; deixa o item atual à vista.
  const ativo = $("algoritmos").querySelector("[aria-current]");
  $("algoritmos").scrollLeft = ativo.offsetLeft - $("algoritmos").offsetLeft - 40;
  for (const a of $("grupos").children) a.ariaCurrent = a.hash === `#${grupo}` ? "true" : null;
  $("todos").hidden = !!algoritmo;
  $("um").hidden = $("passos").hidden = !algoritmo;
  $("velocidade").value = algoritmo ? 25 : GRUPOS[grupo].velocidade;
  scrollTo(0, 0);
  montar();
}

$("tocar").onclick = () => tocando ? irPara(posicao) : tocar();
$("anterior").onclick = () => irPara(posicao - 1);
$("proximo").onclick = () => irPara(posicao + 1);
$("tempo").oninput = e => irPara(+e.target.value);
$("caso").onchange = e => { caso = e.target.value; montar(); };
addEventListener("keydown", e => {
  if (e.ctrlKey || e.altKey || e.metaKey || e.target.closest("input, select, button, a, pre")) return;
  if (e.key === " ") { e.preventDefault(); $("tocar").click(); }
  if (algoritmo && e.key === "ArrowLeft") $("anterior").click();
  if (algoritmo && e.key === "ArrowRight") $("proximo").click();
});
addEventListener("hashchange", navegar);
navegar();
