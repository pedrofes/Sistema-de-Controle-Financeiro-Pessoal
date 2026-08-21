import sqlite3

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
    pass

def registrar_receita():
    pass

def registrar_despesa():
    pass

def listar_transações():
    pass

def consultar_transacoes_por_catgoria():
    pass

def consultar_transacoes_por_periodo():
    pass

def exibir_resumo_financeiro():
    pass

def exbir_gastos_por_categoria():
    pass

def excluir_transacao():
    pass

def encerrar_programa():
    print('Programa encerrado.')


def menu():
    while True:
        print('==== Menu do Sistema de Pedidos ====')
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
            listar_transações()
        elif opcao == 6:
            consultar_transacoes_por_catgoria()
        elif opcao == 7:
            consultar_transacoes_por_periodo()
        elif opcao == 8:
            exibir_resumo_financeiro()
        elif opcao == 9:
            exbir_gastos_por_categoria()
        elif opcao == 10:
            excluir_transacao()
        elif opcao == 11:
            encerrar_programa()
            break
        else:
            print('Digite apenas o número de uma das opções apresentadas pelo sistema.')


menu()