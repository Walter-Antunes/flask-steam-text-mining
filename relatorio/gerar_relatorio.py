import os
import pandas as pd

BENCHMARK_FILE = "datasets/resultados/benchmark_classificacao.csv"
TOPICOS_FILE = "datasets/resultados/topicos_lda.csv"
PROCESSADO_FILE = "datasets/processado/reviews_processadas.csv"
RAW_FILE = "datasets/bruto/reviews_raw.csv"

OUTPUT_DIR = "datasets/resultados/relatorios"


def gerar_relatorio():

    df_raw = pd.read_csv(RAW_FILE)
    df_processado = pd.read_csv(PROCESSADO_FILE)
    df_benchmark = pd.read_csv(BENCHMARK_FILE)
    df_topicos = pd.read_csv(TOPICOS_FILE)

    total_raw = len(df_raw)
    total_processado = len(df_processado)
    total_descartado = total_raw - total_processado

    melhor_modelo = (
        df_benchmark
        .sort_values("f1_score", ascending=False)
        .iloc[0]
    )

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    caminho_md = os.path.join(
        OUTPUT_DIR,
        "relatorio_projeto.md"
    )

    with open(caminho_md, "w", encoding="utf-8") as f:

        f.write("# Relatório do Projeto\n\n")

        f.write("## Objetivo\n\n")
        f.write(
            "Aplicar técnicas de mineração de texto em reviews da Steam.\n\n"
        )

        f.write("## Pipeline\n\n")
        f.write(
            "- Coleta de reviews\n"
            "- Banco MySQL\n"
            "- Exportação CSV\n"
            "- Pré-processamento\n"
            "- TF-IDF\n"
            "- Word2Vec\n"
            "- Classificação de Sentimento\n"
            "- LDA\n"
            "- Visualizações\n\n"
        )

        f.write("## Dados Coletados\n\n")
        f.write(f"Reviews brutas: {total_raw}\n\n")
        f.write(f"Reviews processadas: {total_processado}\n\n")
        f.write(f"Reviews descartadas: {total_descartado}\n\n")

        f.write("## Benchmark\n\n")
        f.write(df_benchmark.to_markdown(index=False))
        f.write("\n\n")

        f.write("## Melhor Modelo\n\n")
        f.write(
            f"{melhor_modelo['tecnica']} "
            f"(F1 = {melhor_modelo['f1_score']:.4f})\n\n"
        )

        f.write("## Tópicos LDA\n\n")

        for _, row in df_topicos.iterrows():

            f.write(
                f"### Tópico {row['topico']}\n\n"
            )

            f.write(
                f"{row['termos_principais']}\n\n"
            )

        f.write("## Observações\n\n")

        f.write(
            "- O projeto comparou TF-IDF e Word2Vec.\n"
        )

        f.write(
            "- O LDA apresentou melhor interpretabilidade que o K-Means.\n"
        )

        f.write(
            "- O K-Means foi mantido apenas como experimento.\n"
        )

    print("Relatório gerado com sucesso.")
    print(caminho_md)


if __name__ == "__main__":
    gerar_relatorio()