# Sistema de Controle Financeiro com SQLite

## Sobre o projeto

Este projeto é um sistema de controle financeiro desenvolvido em Python e SQLite. O sistema foi criado como parte de uma trilha de estudos voltada à integração de Python com bancos de dados.

Este é o quarto projeto da trilha com foco em bancos de dados. Além de reforçar conceitos trabalhados anteriormente, como chaves primárias e estrangeiras, relacionamentos entre tabelas e operações CRUD, o projeto introduz consultas mais avançadas com `SUM`, `GROUP BY` e `BETWEEN`.

O sistema permite cadastrar categorias e registrar receitas e despesas, além de consultar as transações cadastradas por categoria ou período. Também é possível visualizar um resumo financeiro, calcular os gastos agrupados por categoria e excluir transações.

As datas são validadas em Python e armazenadas no formato `AAAA-MM-DD`, permitindo a realização de consultas por intervalo de datas.

## Funcionalidades

- Cadastrar uma categoria
- Listar categorias cadastradas
- Registrar receita
- Registrar despesa
- Listar transações
- Consultar transações por categoria
- Consultar transações por período
- Exibir resumo financeiro
- Exibir gastos por categoria
- Excluir transação
- Encerrar o programa

## Tecnologias utilizadas

- Python
- SQLite

## Conceitos praticados

- Integração entre Python e SQLite
- Chave primária e chave estrangeira
- Relacionamento entre tabelas
- Criação e manipulação de banco de dados
- Operações SQL com `SELECT`, `INSERT`, `JOIN` e `DELETE`
- Função de agregação `SUM`
- Agrupamento de registros com `GROUP BY`
- Consultas por intervalo com `BETWEEN`
- Consultas parametrizadas
- Uso de `fetchone()` e `fetchall()`
- Validação e padronização de datas com `datetime`
- Persistência e gerenciamento de dados
- Validação de entradas e tratamento de erros em Python
- Cálculo de receitas, despesas e saldo financeiro

## Estrutura do banco de dados

O banco de dados é composto pelas tabelas `categorias` e `transacoes`.

```sql
CREATE TABLE categorias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT UNIQUE NOT NULL
);

CREATE TABLE transacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao TEXT NOT NULL,
    valor REAL NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('Receita', 'Despesa')),
    data DATE NOT NULL,
    categoria_id INTEGER NOT NULL,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
);
```

### Tabela `categorias`

A tabela `categorias` registra as categorias utilizadas para classificar as transações.

Cada registro contém:

- ID da categoria
- Nome da categoria

Exemplos de categorias possíveis são alimentação, transporte, educação e lazer.

### Tabela `transacoes`

A tabela `transacoes` armazena as receitas e despesas registradas no sistema.

Cada registro contém:

- ID da transação
- Descrição da transação
- Valor
- Tipo (`Receita` ou `Despesa`)
- Data
- ID da categoria associada

A coluna `categoria_id` funciona como chave estrangeira e estabelece a relação entre uma transação e sua respectiva categoria.

## Como executar

É necessário ter o Python instalado no computador.

Baixe ou clone o projeto e execute primeiro o arquivo responsável pela criação do banco de dados.

Em seguida, execute o arquivo principal do sistema.

O programa funciona por meio de um menu no terminal, com opções numéricas de 1 a 11.

Para o cadastro de receitas e despesas, as datas devem ser informadas no formato:

`AAAA-MM-DD`

Exemplo:

`2026-08-22`

## Status do projeto

Projeto finalizado.

Tempo de desenvolvimento: 2 dias.

## Autor

Pedro Fonseca Esperidião Silva