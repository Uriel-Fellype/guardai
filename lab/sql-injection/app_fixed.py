"""Versão corrigida do login: consulta parametrizada + senha com hash e salt.

Use depois que o DIO Agent apontar a falha e você tentar a correção por conta própria.
"""
import hashlib
import hmac
import os
import sqlite3


def hash_password(password: str, salt: bytes) -> str:
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()


def create_db() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, salt BLOB, password_hash TEXT)"
    )
    for username, password in [("admin", "S3nh@Forte!"), ("maria", "outra-senha-123")]:
        salt = os.urandom(16)
        con.execute(
            "INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)",
            (username, salt, hash_password(password, salt)),
        )
    con.commit()
    return con


def login(con: sqlite3.Connection, username: str, password: str) -> bool:
    # Consulta parametrizada: o SQL é fixo e os dados vão separados.
    row = con.execute(
        "SELECT salt, password_hash FROM users WHERE username = ?", (username,)
    ).fetchone()
    if row is None:
        return False
    salt, stored = row
    return hmac.compare_digest(hash_password(password, salt), stored)


if __name__ == "__main__":
    con = create_db()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("Acesso liberado" if login(con, user, pwd) else "Acesso negado")
