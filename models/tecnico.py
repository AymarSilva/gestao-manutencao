from models.mongodb import obter_database, proximo_id


def _para_tupla(tecnico):
    return (
        tecnico["_id"],
        tecnico["nome"],
        tecnico["especialidade"]
    )


def listar_tecnicos():
    colecao = obter_database()["TECNICO"]
    return [_para_tupla(item) for item in colecao.find().sort("_id", 1)]


def buscar_tecnico(id_tecnico):
    tecnico = obter_database()["TECNICO"].find_one({"_id": id_tecnico})
    return _para_tupla(tecnico) if tecnico else None


def cadastrar_tecnico(nome, especialidade):
    obter_database()["TECNICO"].insert_one({
        "_id": proximo_id("TECNICO"),
        "nome": nome,
        "especialidade": especialidade
    })


def atualizar_tecnico(id_tecnico, nome, especialidade):
    resultado = obter_database()["TECNICO"].update_one(
        {"_id": id_tecnico},
        {"$set": {
            "nome": nome,
            "especialidade": especialidade
        }}
    )
    return resultado.matched_count


def excluir_tecnico(id_tecnico):
    db = obter_database()
    if db["MANUTENCAO"].count_documents({"id_tecnico": id_tecnico}):
        raise ValueError(
            "Não é possível excluir um técnico com manutenções vinculadas."
        )

    resultado = db["TECNICO"].delete_one({"_id": id_tecnico})
    return resultado.deleted_count
