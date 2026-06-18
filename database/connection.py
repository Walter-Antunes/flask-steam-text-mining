import mysql.connector
from mysql.connector import Error


def get_connection():
    """
    Cria e retorna uma conexão com o banco MySQL.
    Ajuste os parâmetros conforme seu ambiente local.
    """
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="123456",
            database="steam_text_mining"
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None


def test_connection():
    """
    Testa a conexão com o banco e imprime o resultado.
    """
    connection = get_connection()

    if connection:
        print("Conexão com o MySQL realizada com sucesso.")
        connection.close()
        print("Conexão encerrada.")
    else:
        print("Falha ao conectar ao MySQL.")


if __name__ == "__main__":
    test_connection()