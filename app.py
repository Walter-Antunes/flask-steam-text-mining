from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)


@app.route("/")
def dashboard():

    benchmark = pd.read_csv(
        "datasets/resultados/benchmark_classificacao.csv"
    )

    benchmark = benchmark.rename(
    columns={
        "tempo_execucao_segundos": "tempo (s)"
    }
    )

    reviews = pd.read_csv(
        "datasets/processado/reviews_processadas.csv"
    )

    topicos = pd.read_csv(
        "datasets/resultados/topicos_lda.csv"
    )

    total_reviews = len(reviews)

    melhor_modelo = (
        benchmark
        .sort_values("f1_score", ascending=False)
        .iloc[0]
    )

    benchmark_html = benchmark.to_html(
        classes="table table-striped",
        index=False
    )

    nomes_topicos = {
    0: "Experiência Geral e Narrativa",
    1: "Recomendações Positivas",
    2: "Avaliações Curtas e Multilíngues",
    3: "Reviews em Inglês",
    4: "História e Avaliações Positivas"
    }

    topicos_lista = topicos.to_dict(
        orient="records"
    )

    for topico in topicos_lista:

        numero = int(topico["topico"])

        topico["nome"] = nomes_topicos.get(
            numero,
            f"Tópico {numero}"
        )

    df_raw = pd.read_csv(
    "datasets/bruto/reviews_raw.csv"
    )
    
    reviews_brutas = len(df_raw)
    
    reviews_descartadas = (
        reviews_brutas - total_reviews
    )
    
    coherence_score = 0.6526

    return render_template(
    "home.html",

    total_reviews=total_reviews,

    reviews_brutas=reviews_brutas,
    reviews_descartadas=reviews_descartadas,
    coherence_score=coherence_score,

    melhor_tecnica=melhor_modelo["tecnica"],
    melhor_f1=round(
        melhor_modelo["f1_score"],
        4
    ),

    benchmark_html=benchmark_html,
    topicos=topicos_lista
)


if __name__ == "__main__":
    app.run(debug=True)