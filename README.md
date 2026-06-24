# ETL Pipeline

Pipeline de **Extração, Transformação e Carregamento** usando Python e Google Gemini API.

## Fluxo ETL

```
users_input.csv  ──[Extract]──▶  DataFrame  ──[Transform: Gemini]──▶  DataFrame  ──[Load]──▶  users_output.csv
```

| Etapa | O que faz |
|---|---|
| **Extract** | Lê `users_input.csv` com colunas `Nome`, `Conta`, `Cartão` |
| **Transform** | Chama o Gemini 1.5 Flash para gerar uma mensagem personalizada por usuário |
| **Load** | Salva o resultado enriquecido em `users_output.csv` |

## Instalação

```bash
pip install google-generativeai pandas
```

## Configuração

Defina sua chave da Gemini API como variável de ambiente:

```bash
# Linux/macOS
export GEMINI_API_KEY="sua_chave_aqui"

# Windows (PowerShell)
$env:GEMINI_API_KEY="sua_chave_aqui"
```

> Obtenha sua chave gratuita em: https://aistudio.google.com/app/apikey

## Execução

```bash
python etl_pipeline.py
```

## Saída esperada

```
==================================================
  ETL Pipeline
==================================================

[EXTRACT] Lendo arquivo: users_input.csv
[EXTRACT] 5 usuários carregados.

[TRANSFORM] Gerando mensagens personalizadas com IA...
  ✓ Ana Souza: Olá, Ana! Seu cartão Gold é a chave para...
  ...

[LOAD] Pipeline concluído! Arquivo salvo em: users_output.csv
[LOAD] 5 registros processados com sucesso.
```

## Estrutura do projeto

```
etl-santander/
├── etl_pipeline.py     # Script principal
├── users_input.csv     # Dados de entrada
├── users_output.csv    # Gerado após execução
└── README.md
```
