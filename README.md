# Expense Manager (Gerenciador Simples de Gastos Pessoais)

[![CI - Expense Manager](https://github.com/SEU_USUARIO/SEU_REPOSITORIO/actions/workflows/ci.yml/badge.svg)](https://github.com/SEU_USUARIO/SEU_REPOSITORIO/actions/workflows/ci.yml)

## 🌐 Deploy e Execução na Nuvem (Link Público)
[![Run on Replit](https://replit.com/badge/github/SEU_USUARIO/SEU_REPOSITORIO)](https://replit.com/github/SEU_USUARIO/SEU_REPOSITORIO)

*(Clique no botão acima para abrir a aplicação e executá-la diretamente do seu navegador, sem precisar instalar nada!)*

## 📌 O Problema
Muitas pessoas sofrem com o descontrole financeiro devido aos "gastos invisíveis" do dia a dia (o café, o lanche, o transporte por aplicativo). Esses pequenos valores, quando somados, podem desorganizar o orçamento mensal e causar estresse financeiro. 

## 💡 A Solução
O **Expense Manager** é uma aplicação de Interface de Linha de Comando (CLI) que permite registrar, visualizar e resumir gastos diários de forma rápida. Ele ajuda a amenizar a dor da desorganização financeira, trazendo visibilidade para onde o dinheiro está indo.

**Público-alvo:** Pessoas que desejam um controle financeiro simples, rápido e direto pelo terminal, sem a complexidade de planilhas gigantescas ou aplicativos repletos de anúncios.

## 🚀 Funcionalidades Principais
- **Adicionar gasto:** Registra valor, categoria e descrição.
- **Listar gastos:** Exibe todos os gastos cadastrados com seus IDs.
- **Resumo por categoria:** Mostra o total gasto agrupado por categorias (ex: Alimentação, Transporte).
- **Conversão de Moeda em Tempo Real:** Consome a *Frankfurter API* para converter o total dos seus gastos de BRL para USD e EUR.
- **Remover gasto:** Exclui um registro específico pelo ID.

## 🛠️ Tecnologias e Boas Práticas
- **Linguagem:** Python 3.9+
- **Bibliotecas:** `typer` (CLI), `rich` (Interface visual no terminal)
- **Armazenamento:** JSON local (`expenses.json`)
- **Versionamento Semântico:** v1.0.0 (definido no `pyproject.toml`)
- **Dependências Declaradas:** Utilização do `pyproject.toml`
- **Testes Automatizados:** `pytest`
- **Linting e Análise Estática:** `ruff`
- **Integração Contínua (CI):** GitHub Actions

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd expense_manager
```

2. Crie e ative um ambiente virtual (recomendado):
```bash
# No Windows
python -m venv venv
venv\Scripts\activate
# No Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. Instale o projeto e suas dependências:
```bash
pip install -e .
```

## 💻 Execução (Uso)
Após a instalação, o comando `gastos` estará disponível no seu terminal.

**Adicionar um gasto:**
```bash
gastos add 25.50 Alimentacao "Lanche da tarde"
```

**Listar os gastos:**
```bash
gastos list
```

**Ver resumo por categoria:**
```bash
gastos summary
```

**Remover um gasto:**
```bash
gastos remove 1
```

**Converter totais (API Pública):**
```bash
gastos convert
```

## 🧪 Qualidade de Código (Testes e Linting)

Para rodar as ferramentas de qualidade, primeiro instale as dependências de desenvolvimento:
```bash
pip install -e .[dev]
```

**Executar testes automatizados (pytest):**
```bash
pytest
```

**Executar linting / análise estática (ruff):**
```bash
ruff check .
```

---
**Autor:** João Pedro Ferreira de Araújo
**Versão:** 1.0.0
