# ATENÇÃO: código VULNERÁVEL DE PROPÓSITO, apenas para estudo em laboratório.
# Não use este código em nenhum sistema real.
#
# Objetivo: servir de alvo para o agente de AppSec (skill vulnerability-analysis).
# Antes de rodar, crie o banco de teste: python examples/criar_banco.py

import sqlite3


def fazer_login(usuario, senha):
    # Conectar ao banco de dados SQLite
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    # Construir a consulta SQL para verificar as credenciais do usuário
    query = f"SELECT * FROM usuarios WHERE username= '{usuario}' AND password = '{senha}'"

    # Consultar o banco de dados para verificar as credenciais do usuário
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()  # Fechar a conexão com o banco de dados

    # Verificar se o usuário foi encontrado e retornar a mensagem apropriada
    if resultado:
        return "Acesso Permitido"
    else:
        return "Acesso Negado"


if __name__ == "__main__":
    nome = input("Usuário: ")
    chave = input("Senha: ")
    print(fazer_login(nome, chave))
