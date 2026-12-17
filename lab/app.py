"""Login de laboratório. Use só localmente, com dados fictícios."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (username TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES ('aluna', 'senha-ficticia')")


def login(username, password):
    query = (
        "SELECT * FROM users WHERE username = '" + username
        + "' AND password = '" + password + "'"
    )
    return db.execute(query).fetchone() is not None


if __name__ == "__main__":
    ok = login(input("Usuário: "), input("Senha: "))
    print("Acesso liberado" if ok else "Acesso negado")
