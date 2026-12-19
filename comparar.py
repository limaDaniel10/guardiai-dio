"""Comparação restrita a dois nomes fixos. Execute com python3 comparar.py."""
import sqlite3
from contextlib import closing
from app import buscar_usuario


def comparar():
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT UNIQUE)")
        nomes = ("Ana", "D'Ávila")
        db.executemany("INSERT INTO usuarios(nome) VALUES (?)", [(n,) for n in nomes])
        for indice, nome in enumerate(nomes, 1):
            print(f"Nome de teste: {nome}")
            # Reprodução limitada do erro. Não recebe entradas externas.
            antes = "SELECT id FROM usuarios WHERE nome = '" + nome + "'"
            print("Antes:", antes)
            try:
                linha = db.execute(antes).fetchone()
            except sqlite3.OperationalError as erro:
                if indice != 2 or "syntax error" not in str(erro):
                    raise
                print("SQLite:", erro)
            else:
                assert indice == 1 and linha == (1,)
                print("SQLite: cadastro encontrado, id =", linha[0])
            depois = buscar_usuario(db, nome)
            assert depois == (indice,)
            print("Depois: consulta parametrizada, id =", depois[0], end="\n\n")
        print("Comparação concluída. Os dois cadastros continuam no banco.")
        assert db.execute("SELECT COUNT(*) FROM usuarios").fetchone() == (2,)


if __name__ == "__main__":
    comparar()
