import json
import time
from datetime import datetime

import requests

from database.connection import get_connection


JOGOS = {
    "Counter-Strike 2": 730,
    "Dota 2": 570,
    "Terraria": 105600,
    "The Witcher 3": 292030,
    "Red Dead Redemption 2": 1174180,
    "Stardew Valley": 413150,
    "Cyberpunk 2077": 1091500,
    "Hades": 1145360,
    "Portal 2": 620,
    "Baldur's Gate 3": 1086940,
}

LANGUAGE = "portuguese"
REVIEWS_POR_PAGINA = 100
LIMITE_POR_JOGO = 500


def buscar_pagina_reviews(app_id, cursor="*"):
    url = f"https://store.steampowered.com/appreviews/{app_id}"

    params = {
        "json": 1,
        "language": LANGUAGE,
        "num_per_page": REVIEWS_POR_PAGINA,
        "filter": "recent",
        "purchase_type": "all",
        "cursor": cursor
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as e:
        print(f"Erro na requisição do app {app_id}: {e}")
        return None

    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar JSON do app {app_id}: {e}")
        return None


def extrair_reviews(data, app_id, nome_jogo):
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

        if registro["review_id_steam"] and registro["texto_review"]:
            reviews_extraidas.append(registro)

    return reviews_extraidas


def salvar_reviews(reviews):
    connection = get_connection()

    if not connection:
        print("Erro ao conectar no banco.")
        return 0, 0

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
            ignorados += 1

    connection.commit()
    cursor.close()
    connection.close()

    return inseridos, ignorados


def coletar_reviews_em_lote():
    total_inseridos = 0
    total_ignorados = 0

    for nome_jogo, app_id in JOGOS.items():
        print(f"\nColetando reviews de: {nome_jogo} ({app_id})")

        cursor = "*"
        coletadas_jogo = 0

        while coletadas_jogo < LIMITE_POR_JOGO:
            data = buscar_pagina_reviews(app_id, cursor)

            if not data:
                break

            reviews = extrair_reviews(data, app_id, nome_jogo)

            if not reviews:
                print("Nenhuma review retornada nesta página.")
                break

            inseridos, ignorados = salvar_reviews(reviews)

            total_inseridos += inseridos
            total_ignorados += ignorados
            coletadas_jogo += len(reviews)

            print(f"Página coletada: {len(reviews)} reviews | Inseridas: {inseridos} | Duplicadas: {ignorados}")

            novo_cursor = data.get("cursor")

            if not novo_cursor or novo_cursor == cursor:
                break

            cursor = novo_cursor

            time.sleep(1)

        print(f"Total coletado para {nome_jogo}: {coletadas_jogo}")

    print("\nColeta em lote finalizada.")
    print(f"Total inseridas: {total_inseridos}")
    print(f"Total duplicadas/ignoradas: {total_ignorados}")


if __name__ == "__main__":
    coletar_reviews_em_lote()