"""Exemplo didático de login com consulta parametrizada e senha derivada."""

import hashlib
import hmac
import secrets
import sqlite3

ITERATIONS = 200_000


def hash_password(password: str, salt: bytes) -> bytes:
    """Deriva um hash de senha com salt usando a biblioteca padrão."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, ITERATIONS
    )


def create_database() -> sqlite3.Connection:
    """Cria um banco temporário em memória com credenciais fictícias."""
    connection = sqlite3.connect(":memory:")
    connection.execute(
        """
        CREATE TABLE users (
            username TEXT PRIMARY KEY,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
        """
    )
    salt = secrets.token_bytes(16)
    connection.execute(
        "INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)",
        ("alice", salt, hash_password("senha-de-laboratorio", salt)),
    )
    return connection


def authenticate(
    connection: sqlite3.Connection, username: str, password: str
) -> bool:
    # Os valores são vinculados como parâmetros, não incorporados à instrução SQL.
    row = connection.execute(
        "SELECT salt, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    if row is None:
        return False

    salt, expected_hash = row
    actual_hash = hash_password(password, salt)
    return hmac.compare_digest(actual_hash, expected_hash)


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
