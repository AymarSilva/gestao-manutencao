from models.mongodb import inicializar_mongodb, sincronizar_contador


def preparar_destino():
    return inicializar_mongodb()


def substituir_documentos(db, nome_colecao, documentos):
    documentos = list(documentos)
    colecao = db[nome_colecao]
    ids_origem = [documento["_id"] for documento in documentos]

    if not documentos:
        colecao.delete_many({})
        return 0

    for documento in documentos:
        colecao.replace_one({"_id": documento["_id"]}, documento, upsert=True)

    # Retira registros que já não existem na origem, mas só depois de gravar
    # os atuais, para evitar apagar os documentos caso a gravação falhe.
    filtro_obsoletos = {"_id": {"$nin": ids_origem}}
    colecao.delete_many(filtro_obsoletos)

    if documentos:
        sincronizar_contador(
            nome_colecao,
            max(documento["_id"] for documento in documentos)
        )
    return len(documentos)
