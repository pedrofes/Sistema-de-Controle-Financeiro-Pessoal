import sqlite3

conexao = sqlite3.connect('registros_financeiros.db')

cursor = conexao.cursor()

cursor.execute('''
CREATE TABLE categorias(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT UNIQUE NOT NULL);
'''
)

cursor.execute('''
CREATE TABLE transacoes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao TEXT NOT NULL,
    valor REAL NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN('Receita','Despesa')),
    data DATE NOT NULL,
    categoria_id INTEGER NOT NULL,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);
'''
)


conexao.commit()
conexao.close()