import json
from datetime import datetime
import requests
from database.connection import get_connection


def fetch_reviews(app_id, language="portuguese", num_per_page=20):
    """
    Busca reviews de um jogo na API pública da Steam.
    """
    url = f"https://store.steampowered.com/appreviews/{app_id}"

    params = {
        "json": 1,
        "language": language,
        "num_per_page": num_per_page,
        "filter": "recent",
        "purchase_type": "all"
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()
        return data

    except requests.RequestException as e:
        print(f"Erro na requisição para a Steam: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar JSON: {e}")
        return None


def extract_reviews(data, app_id, nome_jogo):
    """
    Extrai apenas os campos relevantes da resposta da API.
    """
    if not data or "reviews" not in data:
        return []

    reviews_extraidas = []

    for review in data["reviews"]:
        registro = {
            "review_id_steam": review.get("recommendationid"),
            "jogo_id": str(app_id),
            "nome_jogo": nome_jogo,
            "texto_review": review.get("review", "").strip(),
            "recomendado": review.get("voted_up"),
            "idioma": review.get("language"),
            "data_review": datetime.fromtimestamp(review.get("timestamp_created")) if review.get("timestamp_created") else None,
            "horas_jogadas": round(review.get("author", {}).get("playtime_forever", 0) / 60, 2),
            "votos_uteis": review.get("votes_up", 0),
            "votos_engracados": review.get("votes_funny", 0),
            "autor": review.get("author", {}).get("steamid")
        }
        reviews_extraidas.append(registro)

    return reviews_extraidas


def print_reviews_formatadas(reviews):
    """
    Imprime as reviews já tratadas.
    """
    if not reviews:
        print("Nenhuma review extraída.")
        return

    print(f"Total de reviews extraídas: {len(reviews)}\n")

    for i, review in enumerate(reviews, start=1):
        print(f"Review {i}")
        print(f"ID Steam: {review['review_id_steam']}")
        print(f"Jogo ID: {review['jogo_id']}")
        print(f"Nome do jogo: {review['nome_jogo']}")
        print(f"Recomendada: {review['recomendado']}")
        print(f"Idioma: {review['idioma']}")
        print(f"Data da review: {review['data_review']}")
        print(f"Horas jogadas: {review['horas_jogadas']}")
        print(f"Votos úteis: {review['votos_uteis']}")
        print(f"Votos engraçados: {review['votos_engracados']}")
        print(f"Autor: {review['autor']}")
        print(f"Texto: {review['texto_review'][:300]}")
        print("-" * 60)


def save_reviews_to_db(reviews):
    connection = get_connection()

    if not connection:
        print("Erro ao conectar no banco.")
        return

    cursor = connection.cursor()

    query = """
    INSERT INTO reviews_raw (
        review_id_steam,
        jogo_id,
        nome_jogo,
        texto_review,
        recomendado,
        idioma,
        data_review,
        horas_jogadas,
        votos_uteis,
        votos_engracados,
        autor
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    inseridos = 0
    ignorados = 0

    for review in reviews:
        try:
            values = (
                review["review_id_steam"],
                review["jogo_id"],
                review["nome_jogo"],
                review["texto_review"],
                review["recomendado"],
                review["idioma"],
                review["data_review"],
                review["horas_jogadas"],
                review["votos_uteis"],
                review["votos_engracados"],
                review["autor"]
            )

            cursor.execute(query, values)
            inseridos += 1

        except Exception:
            # aqui entra duplicado (UNIQUE)
            ignorados += 1

    connection.commit()

    print(f"Reviews inseridas: {inseridos}")
    print(f"Reviews ignoradas (duplicadas): {ignorados}")

    cursor.close()
    connection.close()


if __name__ == "__main__":
    print("INICIANDO SCRAPER...")

    app_id_teste = 730
    nome_jogo_teste = "Counter-Strike 2"

    data = fetch_reviews(app_id_teste, language="portuguese", num_per_page=20)
    reviews = extract_reviews(data, app_id_teste, nome_jogo_teste)

    save_reviews_to_db(reviews)