"""Exemplo didático vulnerável a SQL Injection. Não use em produção."""

import sqlite3


def create_database() -> sqlite3.Connection:
    """Cria um banco temporário em memória com um usuário fictício."""
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("alice", "senha-de-laboratorio"),
    )
    return connection


def authenticate(
    connection: sqlite3.Connection, username: str, password: str
) -> bool:
    # VULNERÁVEL: dados do usuário são concatenados diretamente no SQL.
    query = (
        "SELECT 1 FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchone() is not None


def main() -> None:
    connection = create_database()
    try:
        username = input("Usuário de laboratório: ")
        password = input("Senha de laboratório: ")
        if authenticate(connection, username, password):
            print("Login aceito.")
        else:
            print("Login recusado.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
