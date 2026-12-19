# Cria o banco de testes (SQLite) usado pelo examples/app.py.
# Os dados abaixo são FICTÍCIOS, só para laboratório.

import sqlite3

conexao = sqlite3.connect('banco_de_dados.db')
cursor = conexao.cursor()

cursor.execute("DROP TABLE IF EXISTS usuarios")
cursor.execute(
    "CREATE TABLE usuarios ("
    "id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "username TEXT NOT NULL, "
    "password TEXT NOT NULL)"
)
cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", ("aluno", "senha-de-teste"))
cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", ("professor", "outra-senha-de-teste"))

conexao.commit()
conexao.close()
print("Banco de testes criado: banco_de_dados.db")
