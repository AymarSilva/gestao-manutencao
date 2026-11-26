from config import obter_conexao


TABELAS_PERMITIDAS = {"EQUIPAMENTO", "TECNICO", "MANUTENCAO"}


def ler_tabela(nome_tabela):
    nome_tabela = nome_tabela.upper()
    if nome_tabela not in TABELAS_PERMITIDAS:
        raise ValueError(f"Tabela Oracle não permitida: {nome_tabela}")

    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(f"SELECT * FROM {nome_tabela}")
            nomes_colunas = [coluna[0].lower() for coluna in cursor.description]
            return [
                dict(zip(nomes_colunas, linha))
                for linha in cursor.fetchall()
            ]
