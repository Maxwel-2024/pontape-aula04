# Boletim Escolar Interativo 📈

Este projeto apresenta a evolução de um sistema de gerenciamento de notas escolares através de 5 versões progressivas, partindo da lógica de programação básica até a Orientação a Objetos (POO).

---

## 📂 Resumo das Versões

### 🔹 Versão 1 — Um Aluno, Uma Nota
* **Arquivo:** `parte_v1.py`
* **O que faz:** Captura o nome de um único aluno e apenas uma nota via terminal. Valida se a nota está entre 0 e 10 e exibe se o aluno foi Aprovado (nota $\ge 5$) ou Reprovado.
* **Conceitos:** `input()`, `float()`, `if/else` e f-strings.

### 🔹 Versão 2 — Várias Notas e Média
* **Arquivo:** `parte_v2.py`
* **O que faz:** Evolui o sistema para capturar 4 notas bimestrais de um único aluno. Calcula a média aritmética e adiciona uma terceira classificação: Aprovado (média $\ge 7$), Recuperação ($5 \le \text{média} < 7$) ou Reprovado (média $< 5$).
* **Conceitos:** Listas (`[]`), loop `for` com `range()`, funções `sum()` e `len()`, e estrutura `if/elif/else`.

### 🔹 Versão 3 — Vários Alunos
* **Arquivo:** `parte_v3.py`
* **O que faz:** Transforma o script em um programa contínuo gerenciado por um menu interativo. Permite cadastrar múltiplos alunos e salvá-los temporariamente. Ao listar, exibe o boletim de cada um e um painel de resumo da turma (total de alunos, quantidade por situação, maior e menor média).
* **Conceitos:** Loop infinito `while True`, controle de fluxo com `break`, lista de dicionários e lógica de comparação para encontrar máximos e mínimos.

### 🔹 Versão 4 — Refatoração em Funções
* **Arquivo:** `parte_v4.py`
* **O que faz:** Mantém exatamente as mesmas funcionalidades e comportamento da Versão 3, mas reorganiza o código estruturalmente. O bloco único de código é dividido em funções especialistas com responsabilidades únicas, tornando o fluxo principal (`main`) curto e legível.
* **Conceitos:** Criação de funções (`def`), passagem de parâmetros e retorno de valores (`return`).

### 🔹 Versão 5 — Orientação a Objetos (Final)
* **Arquivo:** `parte_v5.py`
* **O que faz:** Transita o projeto para o paradigma de Orientação a Objetos. Os dados e comportamentos são encapsulados em duas entidades: a classe `Aluno` (responsável por seus próprios dados, média, situação e impressão do boletim) e a classe `Turma` (responsável por armazenar os alunos e gerar as estatísticas do grupo).
* **Conceitos:** Classes (`class`), construtores (`__init__`), variáveis de instância (`self`), atributos, métodos e composição de objetos.