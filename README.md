> Ler em português 🇧🇷 [README.pt-br.md](README.pt-br.md)

# 💡 Numerical Integration

## 📝 Presentation

This project was developed as part of the PAVI 
(Programa de Atividades de Vivência Interdisciplinar) 
program at UFAPE (Universidade Federal do Agreste de Pernambuco), 
under the guidance of Professor Hudson Cavalcante da Silva. 

It explores the fundamental concepts of Integral Calculus through
two complementary perspectives: the exact analytical approach
and the computational numerical approximation.

## 🎯 Objective

The main objective is to implement and analyze numerical integration
algorithms in Python. Emphasizing clean architecture and good development 
practices, the project covers:

- **Analytical Integration:** Exact calculations using known primitives.
- **Numerical Methods:** Implementation of Riemann Sums, Trapezoidal Rule, 
and Simpson's Rule.
- **Advanced Scenarios:** Handling functions without known primitives
and integrating from discrete experimental data.

## 💻 Language

- **Python 3.14.6**

## 🛠️ Tools

- **uv:** An extremely fast Python package and project manager, 
used to seamlessly handle dependencies and manage the virtual 
environment (`.venv`), avoiding global package conflicts.
- **pytest**: A Python framework used to test project functions and 
assert if they are giving expected results.
- **Typer**: A CLI programming library that offers simple
configurations to terminal commands.
- **SymPy**: A Python library for symbolic mathematics, used as the core 
engine for analytical integration and algebraic evaluations.

## ⚙️ How to install the requirements

If you have **uv** installed, just type in your terminal:
```bash
uv sync
```
Otherwise, use the standard pip installer:
```bash
pip install -r requirements.txt
```

## 🚀 How to use

To interact with the program via the terminal, use the `main.py` entry point. The general syntax is:

```bash
python main.py [EXPRESSION_TYPE] [OPTIONS]
```

### Arguments & Options

* **`EXPRESSION_TYPE`**: Choose between:
  * `original`: If you want the program to find the primitive for you.
  * `primitive`: If you are providing the already integrated primitive function.
* **`--func` / `-f`**: The mathematical function itself (e.g., `x**2`).
* **`--bottom-limit` / `-a`**: The bottom limit of the defined integral.
* **`--top-limit` / `-b`**: The top limit of the defined integral.

### 📌 Examples

**Using the original function:**
```bash
python main.py original -f x**2 -a 0 -b 1
# Will print in the terminal: Result of the integral: 1/3
```

**Using the primitive function:**
```bash
python main.py primitive -f x**3/3 -a 0 -b 1
# Will print in the terminal: Result of the integral: 1/3
```