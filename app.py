import sqlite3
from contextlib import closing


def login(usuario, senha):
    with closing(sqlite3.connect("lab.db")) as conn:
        resultado = conn.execute(
            "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()
    return resultado is not None
