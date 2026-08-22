import sqlite3
from datetime import datetime

def cadastrar_categoria():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    nome_categoria = input('Digite o nome da categoria que deseja adicionar ao sistema: ').strip()


    if not nome_categoria:
        print('Nenhum nome de categoria cadastrado.')
        conexao.close()
        return

    if not any(caractere.isalpha() for caractere in nome_categoria):
        print('O nome da categoria deve conter pelo menos uma letra.')
        conexao.close()
        return

    cursor.execute('''
    SELECT * FROM categorias WHERE nome=?;
    ''', (nome_categoria,)
    )

    categorias_cadastradas = cursor.fetchone()

    if categorias_cadastradas:

        print('A categoria em questão já está cadastrada no sistema.')
        conexao.close()
        return

    else:

        cursor.execute('''
        INSERT INTO categorias (nome) VALUES (?);
        ''', (nome_categoria,)
                        )
        
        print('Categoria adicionada com sucesso ao sistema!')
        conexao.commit()
        conexao.close()

def listar_categorias():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    cursor.execute('''
    SELECT * FROM categorias
    '''
    )

    categorias_cadastradas = cursor.fetchall()

    if categorias_cadastradas:

        for categoria in categorias_cadastradas:
            print(f'{categoria[0]}. {categoria[1]}')
        print('Estas são todas as categorias cadastradas no sistema no momento.')
    else:
        print('Nenhuma categoria cadastrada no momento.')

    conexao.close()

def registrar_receita():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    descricao = input('Digite uma descrição breve da transação: ').strip()
    try:
        valor_transacao = float(input('Digite o valor da receita: ').strip())
    except ValueError:
        print('Digite apenas números para compor o valor da receita.')
        conexao.close()
        return
    try: 
        data_transacao = datetime.strptime(input('Digite a data referente à receita no formato AAAA-MM-DD: ').strip(),
        '%Y-%m-%d')
    except ValueError:
        print('Digite uma data no formato adequado.')
        conexao.close()
        return
    try:
        id_categoria = int(input('Digite o id da categoria da receita: ').strip())
    except ValueError:
        print('Digite apenas números para compor o id categoria.')
        conexao.close()
        return

    if not descricao:
        print('Por favor, digite uma descrição para a receita cadastrada.')
        conexao.close()
        return

    if not any(caractere.isalpha() for caractere in descricao):
        print('O texto da descrição precisa conter pelo menos uma letra.')
        conexao.close()
        return

    if valor_transacao <= 0:
        print('Não incluir valores negativos.')
        conexao.close()
        return

    data_transacao = data_transacao.strftime('%Y-%m-%d')

    cursor.execute('''
    SELECT * FROM categorias WHERE id=?;
    ''',(id_categoria,)
    )

    categoria_confirmada = cursor.fetchone()


    if categoria_confirmada:
        cursor.execute('''
        INSERT INTO transacoes (descricao, valor, tipo, data, categoria_id) VALUES (?,?,?,?,?);
        ''', (descricao, valor_transacao, 'Receita', data_transacao, id_categoria)
        )

        conexao.commit()
        
        cursor.execute('''
        SELECT * FROM transacoes WHERE data=? AND tipo=?;
        ''', (data_transacao,'Receita')
        )

        nova_receita = cursor.fetchall()

        if nova_receita:
            print("Nova receita cadastrada. Estas são todas as receitas disponíveis na data cadastrada: ")
            for receita in nova_receita:
                print(f'{receita[0]}. {receita[1]} - Valor: {receita[2]} - Tipo: {receita[3]} - Data: {receita[4]} - Categoria: {receita[5]}')
        else:
            print('Erro. A receita não foi cadastrada.')


    else:
        print('O id digitado não pertence a uma das categorias cadastradas.')

    conexao.close()

def registrar_despesa():
    conexao = sqlite3.connect('registros_financeiros.db')
    
    cursor = conexao.cursor()
    
    descricao = input('Digite uma descrição breve da transação: ').strip()
    try:
        valor_transacao = float(input('Digite o valor da despesa: ').strip())
    except ValueError:
        print('Digite apenas números para compor o valor da despesa.')
        conexao.close()
        return
    try:
        data_transacao = datetime.strptime(input('Digite a data referente à despesa no formato AAAA-MM-DD: ').strip(),
        '%Y-%m-%d')
    except ValueError:
        print('Digite uma data no formato adequado.')
        conexao.close()
        return
    try:
        id_categoria = int(input('Digite o id da categoria da despesa: ').strip())
    except ValueError:
        print('Digite apenas números para compor o id categoria.')
        conexao.close()
        return
    
    if not descricao:
        print('Por favor, digite uma descrição para a despesa cadastrada.')
        conexao.close()
        return

    if not any(caractere.isalpha() for caractere in descricao):
        print('O texto da descrição precisa conter pelo menos uma letra.')
        conexao.close()
        return

    if valor_transacao <= 0:
        print('Não incluir valores negativos.')
        conexao.close()
        return

    data_transacao = data_transacao.strftime('%Y-%m-%d')

    cursor.execute('''
    SELECT * FROM categorias WHERE id=?;
    ''',(id_categoria,)
    )

    categoria_confirmada = cursor.fetchone()


    if categoria_confirmada:
        cursor.execute('''
        INSERT INTO transacoes (descricao, valor, tipo, data, categoria_id) VALUES (?,?,?,?,?);
        ''', (descricao, valor_transacao, 'Despesa', data_transacao, id_categoria)
        )

        conexao.commit()
        
        cursor.execute('''
        SELECT * FROM transacoes WHERE data=? AND tipo=?;
        ''', (data_transacao,'Despesa')
        )

        nova_despesa = cursor.fetchall()

        if nova_despesa:
            print("Nova despesa cadastrada. Estas são todas as despesas disponíveis na data cadastrada: ")
            for despesa in nova_despesa:
                print(f'{despesa[0]}. {despesa[1]} - Valor: {despesa[2]} - Tipo: {despesa[3]} - Data: {despesa[4]} - Categoria: {despesa[5]}')
        else:
            print('Erro. A despesa não foi cadastrada.')


    else:
        print('O id digitado não pertence a uma das categorias cadastradas.')

    conexao.close()
    

def listar_transacoes():
    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    cursor.execute('''
    SELECT transacoes.descricao, 
           transacoes.valor, 
           transacoes.tipo, 
           transacoes.data, 
           categorias.nome
    FROM transacoes
    JOIN categorias
    ON transacoes.categoria_id = categorias.id;
    ''')

    todas_as_transacoes = cursor.fetchall()

    if todas_as_transacoes:
        for transacao in todas_as_transacoes:
            print(f'{transacao[0]} - R$ {transacao[1]} - {transacao[2]} - {transacao[3]} - Categoria: {transacao[4]}')
        print('Estas são todas as transações listadas no sistema.')
    else:
        print("Nenhuma transação registrada no sistema.")

    conexao.close()

def consultar_transacoes_por_categoria():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    categoria_desejada = input('Digite o nome da categoria para verificar as transações: ').strip()

    cursor.execute('''
    SELECT * FROM categorias WHERE nome=?;
    ''', (categoria_desejada,))

    categoria_encontrada = cursor.fetchone()

    if not categoria_encontrada:
        print('Categoria não encontrada nos registros.')
        conexao.close()
        return

    cursor.execute('''
    SELECT transacoes.descricao, transacoes.valor, transacoes.tipo, transacoes.data
    FROM transacoes
    JOIN categorias
    ON transacoes.categoria_id = categorias.id 
    WHERE categorias.nome= ?;
    ''',(categoria_desejada,))

    categoria_selecionada = cursor.fetchall()

    if categoria_selecionada:
        for categoria in categoria_selecionada:
            print(f'{categoria[0]} - Valor: R$ {categoria[1]} - Tipo: {categoria[2]} - Data: {categoria[3]}.')
        print('Estas são todas as transações registradas nesta categoria.')
    else:
        print('Nenhuma transação cadastrada nessa categoria até o momento.')

    conexao.close()


def consultar_transacoes_por_periodo():
    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    try:
        data_inicio = datetime.strptime(input('Digite a data inicial no formato AAAA-MM-DD: ').strip(),
        '%Y-%m-%d'
        )

        data_final = datetime.strptime(input('Digite a data final no formato AAAA-MM-DD ').strip(),
        '%Y-%m-%d'
        )
        
    except ValueError:
        print('Digite uma data válida no formato AAAA-MM-DD.')
        conexao.close()
        return
    
    if data_inicio > data_final:
        print('A data de início do período não pode ser posterior à data final.')
        conexao.close()
        return

    data_inicio = data_inicio.strftime('%Y-%m-%d')
    data_final = data_final.strftime('%Y-%m-%d')    

    cursor.execute('''
    SELECT categorias.nome, transacoes.descricao, transacoes.valor, transacoes.tipo
    FROM transacoes
    JOIN categorias
    ON transacoes.categoria_id = categorias.id
    WHERE transacoes.data BETWEEN ? AND ?;
    ''', (data_inicio, data_final))

    transacoes_encontradas = cursor.fetchall()

    if transacoes_encontradas:
        print(f'Estas são todas as transações cadastradas no período de {data_inicio} a {data_final}')
        for transacao in transacoes_encontradas:
            print(f'{transacao[0]} - Descrição: {transacao[1]} - Valor: R$ {transacao[2]} - Tipo: {transacao[3]}.')
    else:
        print(f'Nenhuma transação cadastrada no período entre os dias {data_inicio} e {data_final}.')

    conexao.close()


def exibir_resumo_financeiro():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    cursor.execute('''SELECT SUM (valor) FROM transacoes WHERE tipo=?;
    ''',('Receita',))

    total_receita = cursor.fetchone()[0]

    if total_receita is None:
        total_receita = 0
        
    cursor.execute('''SELECT SUM (valor) FROM transacoes WHERE tipo=?;
    ''',('Despesa',))

    total_despesa = cursor.fetchone()[0]

    if total_despesa is None:
        total_despesa = 0

    if total_receita >= total_despesa:
        print(f'Total das receitas: R$ {total_receita}')
        print(f'Total das despesas: R$ {total_despesa}')
        print(f'Saldo atual: R$ {total_receita - total_despesa}.')

    else:
        print(f'Total de despesas: R$ {total_despesa}')
        print(f'Total das receitas: R$ {total_receita}')
        print(f'Saldo atual: - R$ {total_despesa - total_receita}.')

    conexao.close()

def exibir_gastos_por_categoria():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    cursor.execute('''
    SELECT categorias.nome, SUM(transacoes.valor)
    FROM transacoes
    JOIN categorias
    ON transacoes.categoria_id = categorias.id
    WHERE transacoes.tipo = ?
    GROUP BY categorias.nome;
    ''', ('Despesa',))

    gastos_por_categoria = cursor.fetchall()

    if gastos_por_categoria:
        print('==== GASTOS POR CATEGORIA ====')

        for categoria in gastos_por_categoria:
            print(f'{categoria[0]} - Total gasto: R$ {categoria[1]}')

    else:
        print('Nenhuma despesa cadastrada no sistema.')

    conexao.close()

def excluir_transacao():

    conexao = sqlite3.connect('registros_financeiros.db')

    cursor = conexao.cursor()

    try:
        transacao_excluida = int(input('Digite o número de id da transação que você deseja excluir do cadastro: ').strip())
    except ValueError:
        print('Digite apenas números.')
        conexao.close()
        return

    cursor.execute('''
    SELECT * FROM transacoes WHERE transacoes.id=?;''', (transacao_excluida,))

    id_confirmado = cursor.fetchone()

    if id_confirmado:
        cursor.execute('''
        DELETE FROM transacoes WHERE transacoes.id = ?; ''', (transacao_excluida,))

        conexao.commit()

        print('Transação excluída com sucesso!')

    else:
        print('ID para exclusão não encontrado no cadastro.')

    conexao.close()


def encerrar_programa():
    print('Programa encerrado.')


def menu():
    while True:
        print('==== SISTEMA DE CONTROLE FINANCEIRO ====')
        print('Confira as opções abaixo:')
        print('1. Cadastrar uma categoria')
        print('2. Listar categorias cadastradas')
        print('3. Registrar receita')
        print('4. Registrar despesa')
        print('5. Listar transações')
        print('6. Consultar transações por categoria')
        print('7. Consultar transações por período')
        print('8. Exibir resumo financeiro')
        print('9. Exibir gastos por categoria')
        print('10. Excluir transação')
        print('11. Encerrar o programa')

        try:
            opcao = input('Digite o número da opção que deseja acessar: ').strip()
            opcao = int(opcao)
        except ValueError:
            print('Digite apenas números.')
            continue

        if opcao == 1:
            cadastrar_categoria()
        elif opcao == 2:
            listar_categorias()
        elif opcao == 3:
            registrar_receita()
        elif opcao == 4:
            registrar_despesa()
        elif opcao == 5:
            listar_transacoes()
        elif opcao == 6:
            consultar_transacoes_por_categoria()
        elif opcao == 7:
            consultar_transacoes_por_periodo()
        elif opcao == 8:
            exibir_resumo_financeiro()
        elif opcao == 9:
            exibir_gastos_por_categoria()
        elif opcao == 10:
            excluir_transacao()
        elif opcao == 11:
            encerrar_programa()
            break
        else:
            print('Digite apenas o número de uma das opções apresentadas pelo sistema.')


menu()