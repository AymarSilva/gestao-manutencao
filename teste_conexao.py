
from config import obter_conexao

try:
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute("SELECT 'Conexao Oracle OK' FROM dual")
            print(cursor.fetchone()[0])
except Exception as erro:
    print("Erro ao conectar ao Oracle:")
    print(erro)
