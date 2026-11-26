from models.mongodb import inicializar_mongodb


try:
    db = inicializar_mongodb()
    db.command("ping")
    print("Conexao MongoDB OK")
    for nome in ("EQUIPAMENTO", "TECNICO", "MANUTENCAO"):
        print(f"{nome}: {db[nome].count_documents({})} documento(s)")
except Exception as erro:
    print("Falha na conexão com MongoDB:", erro)
