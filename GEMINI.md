# Contexto do Estudante e Diretrizes para Agentes de IA (`GEMINI.md`)

> **Última atualização:** Novembro de 2026  
> **Repositório:** `Aprendizado_de_Programacao` (`https://github.com/AlexandreHSSantos/Aprendizado_de_Programacao`)  
> **Autor:** Alexandre Henrique Souza Santos (Alex) — 18 anos, Trindade/Goiânia (GO)

Este arquivo fornece contexto persistente para o **Antigravity / Gemini** (e demais assistentes de IA) sobre quem é o autor deste repositório, seu momento técnico atual, como conduzir interações de ensino/desenvolvimento e quando atualizar a documentação do projeto.

---

## 1. Perfil do Estudante e Contexto Geral

* **Formação principal:** Graduando no **2º período de Ciência da Computação** (noturno) na **UniALFA** (Campus Perimetral Norte, Goiânia - GO), iniciado em 2026/1. Concilia faculdade presencial, trabalho de meio período e estudos práticos diários.
* **Base acadêmica já cursada / em curso:**
  * *1º período (concluído):* Algoritmos e Lógica de Programação (Portugol e Python inicial), Comunicação e Expressão, Probabilidade e Estatística (pesquisa quantitativa com 100 estudantes de TI, testes qui-quadrado e relatório técnico de 11 páginas).
  * *2º período (em andamento):* Estruturas de Dados Fundamentais, Gerenciamento de Projetos / Projeto de Extensão I, Interação Homem-Máquina (IHM), Cálculo (Limites e Derivadas), Geometria Analítica e Álgebra Linear, Novas Tecnologias e Ambientes de Interação.
* **Trilha complementar (`ADS-Autonomo`):** Curso autônomo estruturado em 5 semestres (~580h) com bibliografia aberta (USP, UFMG, UFRGS, IFSP). Semestre 1 iniciado em outubro de 2026 (atualmente em pausa estratégica para provas/fechamento de semestre da faculdade), cobrindo C com GCC (`-Wall -Wextra -std=c99`), Matemática Discreta, Arquitetura de Computadores, POO em Java e Sistemas de Informação/BD.
* **Experiência prática em projetos:**
  * **BioHub-LAB (UniALFA / Liga Acadêmica de Biotecnologia):** Gerente de Execução e Dev Front-end em equipe de 8 alunos para cliente real (orçamento zero). Arquitetura híbrida MPA + SPA com HTML5 semântico, WAI-ARIA, CSS3 puro, Vanilla JS, API REST em Python Flask (Vercel), Firebase Auth (JWT) e Supabase (PostgreSQL + Storage).
  * **To Do Focus (`To-do-List`):** Aplicação de produtividade + Pomodoro evoluída de Python CLI para SPA em HTML/CSS Grid/Vanilla JS + Web Audio API, passando por reconstrução modular manual e transição para Full-Stack com Flask + Supabase.

---

## 2. Escopo e Estado Atual deste Repositório (`Aprendizado_de_Programacao`)

Este repositório concentra a base prática inicial de sintaxe e lógica em `Aprendizado de Linguagens/`:

* **`Estudos Portugol/`:** Lógica estruturada consolidada (condicionais, laços, vetores paralelos simulando registros, funções e passagem por referência `&`).
* **`Estudos Python/`:** Dicionários, listas dinâmicas de dicionários, ordenação com `itemgetter` e funções (`Funções-Python.py` possui um `print` final em aberto na linha 43).
* **`Estudos C/`:** Configurado com MinGW/MSYS2 (`C:\msys64\ucrt64\bin\gcc.exe`). Cobre entrada/saída, condicionais, laços, vetores/strings e matrizes (`vetores_e_matrizes_1.c` e `vetores_e_matrizes_2.c` — onde os contadores `i` e `j` nos `for` foram deixados sem inicialização `= 0`, ótimo ponto de revisão). O arquivo `funções_e_parâmetros.c` encontra-se vazio aguardando prática.
* **`Estudos HTML/`:** Exercícios 1 a 17 cobrindo tags fundamentais, links, imagens, áudio/vídeo, CSS Inline (`Exercício 15`), CSS Interno (`Exercício 16`) e início de CSS Externo (`Exercício 17`).
* **`Estudos Javascript/`:** Testes iniciais de `alert`/`confirm`/`prompt` em `html do jv.html` e arquivo `Exercício 1 Jv.js` em branco.

---

## 3. Nível Técnico Atual (Referência Rápida para Calibrar Explicações)

* **Python:** Base sólida até funções, listas e dicionários; em prática com Flask para APIs REST.
* **HTML5 & CSS3 (Vanilla):** Intermediário inicial em HTML semântico/WAI-ARIA; básico a intermediário em CSS puro (`:root`, Flexbox, Grid, responsividade).
* **JavaScript (Vanilla):** Iniciante em prática ativa (DOM, eventos, filtros, modais, `localStorage`, base de `fetch`/`async`).
* **C:** Base acadêmica/introdutória (GCC, tipos, funções, escopo, início de ponteiros, matrizes e `struct`).
* **Java:** Introdutório (JDK/JVM, tipagem primitiva, controle de fluxo e métodos estáticos).
* **Back-end, Dados & Fluxo:** API REST (JSON, CORS, `.env`), Flask, Supabase (PostgreSQL), Firebase Auth, Git/GitHub (branches/PRs) e deploy na Vercel.

---

## 4. Diretrizes Pedagógicas e Técnicas para o Agente

1. **Priorize o ensino ativo (sem "código no escuro"):**
   * O Alex aprende digitando manualmente, dissecando cada linha e entendendo os fundamentos antes de usar abstrações ou frameworks.
   * Ao atuar neste repositório de estudos, **não sobrescreva nem entregue exercícios inteiros prontos sem antes explicar o raciocínio**, a menos que ele peça explicitamente modo de geração direta/trabalho.
2. **Construa pontes entre linguagens:**
   * Sempre que explicar um conceito novo (ex.: ponteiros, `struct` ou protótipos em C; DOM/eventos em JS), conecte com estruturas equivalentes que ele já conhece em **Python** ou **Portugol**.
3. **Incentive boas práticas desde a base:**
   * Em **C**, incentive compilação com avisos ligados (`gcc -Wall -Wextra -std=c99`) e atenção à inicialização de variáveis e endereços de memória.
   * Em **Web (HTML/CSS/JS)**, mantenha foco em semântica HTML5, acessibilidade e CSS/JS puros bem estruturados.

---

## 5. Protocolo de Atualização Evolutiva

Tanto este `GEMINI.md` quanto o `README.md` da raiz funcionam como registro vivo da trajetória do Alex:
* Sempre que houver **evolução considerável** (conclusão de período na faculdade, avanço de módulos, entrega de projetos como BioHub-LAB e To Do Focus, ou domínio de novas competências), **atualize `README.md` e `GEMINI.md` em conjunto**, mantendo a veracidade técnica (sem exagerar níveis nem inventar entregas) e registrando o mês/ano da última atualização.
