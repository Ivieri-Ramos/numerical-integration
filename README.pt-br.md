> Read in English 🇺🇸 [README.md](README.md)

# 💡 Integração Numérica

## 📝 Apresentação

Este projeto foi desenvolvido como parte do programa PAVI (Programa de
Atividades de Vivência Interdisciplinar) da UFAPE (Universidade Federal do
Agreste de Pernambuco), sob a orientação do Professor Hudson Cavalcante da
Silva.

O repositório explora os conceitos fundamentais do Cálculo Integral por
meio de duas perspectivas complementares: a abordagem analítica exata e a
aproximação numérica computacional.

## 🎯 Objetivo

O objetivo principal é implementar e analisar algoritmos de integração
numérica em Python. Com ênfase em uma arquitetura limpa e em boas práticas
de desenvolvimento, o projeto abrange:

- **Integração Analítica:** Cálculos exatos utilizando primitivas
  conhecidas.
- **Métodos Numéricos:** Implementação das Somas de Riemann, Regra dos
  Trapézios e Regra de Simpson.
- **Cenários Avançados:** Manipulação de funções sem primitivas conhecidas
  e integração a partir de dados experimentais discretos.

## 💻 Linguagem

- **Python 3.14.6**

## 🛠️ Ferramentas

- **uv:** Um gerenciador de projetos e pacotes Python extremamente rápido,
  utilizado para lidar com as dependências de forma contínua e gerenciar
  o ambiente virtual (`.venv`), evitando conflitos de pacotes globais.
- **pytest**: Um framework em Python utilizado para testar as funções do projeto e 
garantir que elas estão retornando os resultados esperados.
- **Typer**: Uma biblioteca de programação CLI que oferece configurações
simples para comandos de terminal.
- **SymPy**: Uma biblioteca em Python para matemática simbólica, usada como o motor
principal para integrações analíticas e avaliações algébricas.

## ⚙️ Como instalar as dependências

Se você tem o **uv** instalado, basta digitar no seu terminal:
```bash
uv sync
```
Caso contrário, utilize o instalador padrão pip:
```bash
pip install -r requirements.txt
```

## 🚀 Como usar

Para interagir com o programa via terminal, utilize o arquivo `main.py`. A sintaxe geral é:

```bash
python main.py [TIPO_DE_EXPRESSAO] [OPCOES]
```

### Argumentos e Opções

* **`TIPO_DE_EXPRESSAO`**: Escolha entre:
  * `original`: Se você quer que o programa encontre a primitiva para você.
  * `primitive`: Se você já vai fornecer a função primitiva integrada.
* **`--func` / `-f`**: A função matemática em si (ex.: `x**2`).
* **`--bottom-limit` / `-a`**: O limite inferior (base) da integral definida.
* **`--top-limit` / `-b`**: O limite superior (topo) da integral definida.

### 📌 Exemplos

**Usando a função original:**
```bash
python main.py original -f x**2 -a 0 -b 1
# Imprimirá no terminal: Result of the integral: 1/3
```

**Usando a função primitiva:**
```bash
python main.py primitive -f x**3/3 -a 0 -b 1
# Imprimirá no terminal: Result of the integral: 1/3
```