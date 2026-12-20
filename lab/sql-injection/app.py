"""Login VULNERÁVEL, criado de propósito para estudo em ambiente local.

Peça ao DIO Agent para analisar este arquivo. NÃO use este padrão em código real.
"""
import sqlite3

def create_db() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)")
    con.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [("admin", "S3nh@Forte!"), ("maria", "outra-senha-123")],
    )
    con.commit()
    return con


def login(con: sqlite3.Connection, username: str, password: str) -> bool:
    query = f"SELECT id FROM users WHERE username = '{username}' AND password = '{password}'"
    try:
        return con.execute(query).fetchone() is not None
    except sqlite3.Error:
        return False


if __name__ == "__main__":
    con = create_db()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    print("Acesso liberado" if login(con, user, pwd) else "Acesso negado")
