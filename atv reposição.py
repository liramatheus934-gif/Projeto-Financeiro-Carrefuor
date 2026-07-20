import sqlite3

def rodar_sistema_baguncado():
    # CONEXÃO DIRETA NO MEIO DO CÓDIGO:
    # A conexão com o banco de dados é estabelecida diretamente dentro da função principal,
    # o que dificulta o reuso da conexão ou a troca do banco de dados.
    conexao = sqlite3.connect('vault_original.db')
    cursor = conexao.cursor()

    # CRIAÇÃO DE TABELA MISTURADA:
    # A lógica de criação da tabela está acoplada à inicialização do sistema.
    # Seria melhor separar esta responsabilidade.
    cursor.execute('''CREATE TABLE IF NOT EXISTS suspeitos
                       (id INTEGER PRIMARY KEY, nome TEXT, crime TEXT, periculosidade INTEGER)''')
    conexao.commit()

    # LOOP PRINCIPAL DO SISTEMA (INTERFACE DE USUÁRIO E LÓGICA DE NEGÓCIO MISTURADAS):
    # Este loop gerencia o menu e a interação com o usuário, misturando as responsabilidades
    # da interface (input/print) e da lógica de dados (manipulação do BD).
    while True:
        print("\n--- ARQUIVO MORTO (SISTEMA ANTIGO) ---")
        print("1. Cadastrar Suspeito")
        print("2. Listar Todos")
        print("0. Sair")
        escolha = input("O que deseja? ")

        if escolha == '1':
            # INTERFACE E LÓGICA DE DADOS COLADOS:
            # A coleta de entrada do usuário e a inserção no banco de dados estão diretamente acopladas.
            # Não há validação de entrada robusta antes da tentativa de conversão.
            nome = input("Nome do meliante: ")
            crime = input("Delito: ")
            nivel = input("Nível de perigo (1-10): ")

            # Se o usuário digitar uma letra no nível, o sistema explode aqui!
            # Não há validação separada para garantir que 'nivel' é um número antes de int(nivel).
            try:
                nivel_int = int(nivel)
                cursor.execute("INSERT INTO suspeitos (nome, crime, periculosidade) VALUES (?, ?, ?)",
                               (nome, crime, nivel_int))
                conexao.commit()
                print("Registro jogado na gaveta!")
            except ValueError:
                print("Erro: Nível de perigo deve ser um número inteiro!")

        elif escolha == '2':
            # BUSCA E EXIBIÇÃO MISTURADAS:
            # A recuperação dos dados e a formatação para exibição estão na mesma parte do código.
            # O uso de 'SELECT *' e acesso por índice torna a exibição frágil a mudanças na ordem das colunas.
            cursor.execute("SELECT * FROM suspeitos")
            linhas = cursor.fetchall()
            print("\n--- FICHA CRIMINAL ---")
            if not linhas:
                print("Nenhum suspeito cadastrado.")
            else:
                for linha in linhas:
                    # Se mudarmos a ordem das colunas no SQL, esse print quebra!
                    # Acessar as colunas por nome seria mais robusto, ex: linha['nome'].
                    print(f"ID: {linha[0]} | Suspeito: {linha[1]} | Crime: {linha[2]} | Perigo: {linha[3]}/10")

        elif escolha == '0':
            # ENCERRAMENTO DA CONEXÃO:
            # Fecha a conexão com o banco de dados antes de sair do loop.
            conexao.close()
            print("Desligando...")
            break

        else:
            # TRATAMENTO DE ENTRADA INVÁLIDA NO MENU:
            # Mensagem para opções de menu não reconhecidas.
            print("Comando inválido!")

# PONTO DE ENTRADA DO SCRIPT:
# Garante que a função principal seja executada apenas quando o script for rodado diretamente.
if __name__ == "__main__":
    rodar_sistema_baguncado()