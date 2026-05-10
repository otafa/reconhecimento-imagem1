# Proejto teste, para faculdade.
## foi feito totalmente por IA para um aula de engenharia de prompt

## Aula 05 — Programação Assistida por Inteligência Artificial

Trabalho prático aplicando conceitos de programação assistida por IA, contemplando:
geração, explicação, refatoração e depuração de código, além de publicação de uma
página web utilizando GitHub Pages.

##  Página publicada (GitHub Pages)

**[Acessar a aplicação](https://SEU-USUARIO.github.io/NOME-DO-REPO/)**

> Após habilitar o GitHub Pages, substitua o link acima pelo URL real.

A página utiliza um modelo de **reconhecimento de gestos** (Joinha 👍, Mão aberta ✋, Punho fechado ✊) treinado no **Teachable Machine** (Google) e integrado via **TensorFlow.js**, com interface refatorada em **Bootstrap 5** (responsiva, com barras de progresso para cada classe).

## Estrutura do repositório

```
.
├── index.html                       ← página publicada via GitHub Pages
├── README.md
└── teste-code-assistent/            ← práticas com assistente de código
    ├── num_primos.py                ← Prática 1
    ├── explicacao_num_primo.md      ← Prática 1
    ├── refatoracao.py               ← Prática 2
    ├── explicacao-refatoracao.md    ← Prática 2
    ├── debug.py                     ← Prática 3
    ├── explicacao-debug.md          ← Prática 3
    └── explicacao-pratica4.md       ← Prática 4
```

## Práticas realizadas

### Prática 1 — IA como Copiloto
Solicitação de uma função para verificar se um número é primo, com posterior
explicação linha a linha, otimização (clean code) e reescrita do markdown.

### Prática 2 — Refatoração
Entrega à IA de um código mal estruturado (nomes ruins, `range(len(...))`,
retorno solto, sem documentação) e análise comparativa das melhorias aplicadas.

### Prática 3 — Debug com IA
Código de sistema de venda com 5 erros propositais (sintaxe, tipo, indentação)
entregue à IA para identificação, explicação da causa e proposta de correção.

### Prática 4 — IA Explicando Código
Uso do código refatorado da Prática 2 como entrada para a IA, com pedido
de explicação linha por linha — validando a capacidade da IA de interpretar
código limpo.

## Ferramentas utilizadas

- **Teachable Machine** (Google) — treinamento do modelo
- **TensorFlow.js** — execução do modelo no navegador
- **Bootstrap 5** — estilização responsiva
- **GitHub Pages** — publicação da aplicação
- **VS Code + GitHub Copilot** — assistente de código
- **Python 3** — linguagem das práticas

## Autor

Luiz Otávio — Ciência da Computação
