from models.mongodb import obter_database, proximo_id


def _para_tupla(equipamento):
    return (
        equipamento["_id"],
        equipamento["nome"],
        equipamento["modelo"],
        equipamento["numero_serie"],
        equipamento["status"]
    )


def listar_equipamentos():
    colecao = obter_database()["EQUIPAMENTO"]
    return [_para_tupla(item) for item in colecao.find().sort("_id", 1)]


def buscar_equipamento(id_equipamento):
    equipamento = obter_database()["EQUIPAMENTO"].find_one(
        {"_id": id_equipamento}
    )
    return _para_tupla(equipamento) if equipamento else None


def cadastrar_equipamento(nome, modelo, numero_serie, status):
    db = obter_database()
    db["EQUIPAMENTO"].insert_one({
        "_id": proximo_id("EQUIPAMENTO"),
        "nome": nome,
        "modelo": modelo,
        "numero_serie": numero_serie,
        "status": status
    })


def atualizar_equipamento(
    id_equipamento,
    nome,
    modelo,
    numero_serie,
    status
):
    resultado = obter_database()["EQUIPAMENTO"].update_one(
        {"_id": id_equipamento},
        {"$set": {
            "nome": nome,
            "modelo": modelo,
            "numero_serie": numero_serie,
            "status": status
        }}
    )
    return resultado.matched_count


def excluir_equipamento(id_equipamento):
    db = obter_database()
    if db["MANUTENCAO"].count_documents(
        {"id_equipamento": id_equipamento}
    ):
        raise ValueError(
            "Não é possível excluir um equipamento com manutenções vinculadas."
        )

    resultado = db["EQUIPAMENTO"].delete_one({"_id": id_equipamento})
    return resultado.deleted_count
