"""
ETL Pipeline
Alternativa 2: Arquivo CSV como fonte de dados

Fluxo:
  Extract  → Lê users_input.csv
  Transform → Gera mensagem personalizada via Google Gemini API
  Load     → Salva users_output.csv com as mensagens

Requisitos:
  pip install google-generativeai pandas
  Defina a variável de ambiente GEMINI_API_KEY com sua chave da API.
"""

import os
import pandas as pd
import google.generativeai as genai

# ─────────────────────────────────────────────
# CONFIGURAÇÃO
# ─────────────────────────────────────────────
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise EnvironmentError(
        "Variável de ambiente GEMINI_API_KEY não definida.\n"
        "Execute: export GEMINI_API_KEY='sua_chave_aqui'"
    )

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

INPUT_FILE  = "users_input.csv"
OUTPUT_FILE = "users_output.csv"


# ─────────────────────────────────────────────
# EXTRACT
# ─────────────────────────────────────────────
def extract(filepath: str) -> pd.DataFrame:
    """Lê o CSV de entrada e retorna um DataFrame."""
    print(f"[EXTRACT] Lendo arquivo: {filepath}")
    df = pd.read_csv(filepath)
    print(f"[EXTRACT] {len(df)} usuários carregados.\n")
    return df


# ─────────────────────────────────────────────
# TRANSFORM
# ─────────────────────────────────────────────
def gerar_mensagem(nome: str, conta: str, cartao: str) -> str:
    """Gera uma mensagem personalizada de marketing via Gemini."""
    prompt = (
        f"Você é um assistente financeiro do Santander. "
        f"Crie uma mensagem motivacional e personalizada (máximo 2 frases) "
        f"para o cliente {nome}, titular da conta {conta} com cartão {cartao}. "
        f"Seja amigável, profissional e incentive o uso consciente do crédito."
    )
    resposta = model.generate_content(prompt)
    return resposta.text.strip()


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Enriquece o DataFrame com mensagens personalizadas."""
    print("[TRANSFORM] Gerando mensagens personalizadas com IA...")
    mensagens = []
    for _, row in df.iterrows():
        msg = gerar_mensagem(row["Nome"], row["Conta"], row["Cartao"])
        mensagens.append(msg)
        print(f"  ✓ {row['Nome']}: {msg}")
    df["Mensagem"] = mensagens
    print()
    return df


# ─────────────────────────────────────────────
# LOAD
# ─────────────────────────────────────────────
def load(df: pd.DataFrame, filepath: str) -> None:
    """Salva o DataFrame enriquecido em um novo CSV."""
    df.to_csv(filepath, index=False, encoding="utf-8-sig")
    print(f"[LOAD] Pipeline concluído! Arquivo salvo em: {filepath}")
    print(f"[LOAD] {len(df)} registros processados com sucesso.")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 50)
    print("  ETL Pipeline — Santander Dev Week (DIO)")
    print("=" * 50 + "\n")

    df_raw        = extract(INPUT_FILE)
    df_enriched   = transform(df_raw)
    load(df_enriched, OUTPUT_FILE)
