import csv
import os
import re
import unicodedata
import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer
from nltk.tokenize import word_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
nltk.download("rslp")
nltk.download("stopwords")

INPUT_FILE = "datasets/bruto/reviews_raw.csv"
OUTPUT_FILE = "datasets/processado/reviews_processadas.csv"
MIN_TEXT_LENGTH = 3
STOPWORDS_PT = set(stopwords.words("portuguese"))
STEMMER = RSLPStemmer()


def remove_acentos(texto):
    """
    Remove acentos de um texto.
    """
    return unicodedata.normalize("NFKD", texto).encode("ASCII", "ignore").decode("utf-8")


def limpar_texto(texto):
    """
    Aplica limpeza básica no texto:
    - minúsculas
    - remoção de acentos
    - remoção de pontuação
    - remoção de números
    - remoção de espaços extras
    """
    if not texto:
        return ""

    texto = texto.lower()
    texto = remove_acentos(texto)
    texto = re.sub(r"[^a-zA-Z\s]", " ", texto)
    texto = re.sub(r"\d+", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()

    return texto


def processar_tokens(texto):
    """
    Aplica tokenização, remoção de stopwords e stemming.
    """
    tokens = word_tokenize(texto, language="portuguese")

    tokens_filtrados = []

    for token in tokens:
        if token in STOPWORDS_PT:
            continue

        radical = STEMMER.stem(token)
        tokens_filtrados.append(radical)

    return tokens_filtrados


def processar_reviews():
    """
    Lê o CSV bruto, limpa os textos e gera um CSV processado.
    """
    if not os.path.exists(INPUT_FILE):
        print(f"Arquivo de entrada não encontrado: {INPUT_FILE}")
        return

    reviews_processadas = []
    total_lidas = 0
    total_aprovadas = 0
    total_descartadas = 0

    with open(INPUT_FILE, mode="r", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        for row in reader:
            total_lidas += 1

            texto_original = row.get("texto_review", "")
            texto_limpo = limpar_texto(texto_original)

            if not texto_limpo or len(texto_limpo) < MIN_TEXT_LENGTH:
                total_descartadas += 1
                continue

            tokens = processar_tokens(texto_limpo)
            corpus = " ".join(tokens)
            
            row["texto_limpo"] = texto_limpo
            row["tokens"] = str(tokens)
            row["corpus"] = corpus
            reviews_processadas.append(row)
            total_aprovadas += 1

    if not reviews_processadas:
        print("Nenhuma review válida após o preprocessamento.")
        return

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as outfile:
        fieldnames = list(reviews_processadas[0].keys())
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(reviews_processadas)

    print(f"Preprocessamento concluído com sucesso.")
    print(f"Arquivo gerado: {OUTPUT_FILE}")
    print(f"Total de reviews lidas: {total_lidas}")
    print(f"Total de reviews aprovadas: {total_aprovadas}")
    print(f"Total de reviews descartadas: {total_descartadas}")


if __name__ == "__main__":
    processar_reviews()