from datetime import datetime
from decimal import Decimal

from models.mongodb import obter_database, para_decimal128, para_decimal
from models.mongodb import proximo_id


def _data(data_manutencao):
    if isinstance(data_manutencao, datetime):
        return data_manutencao
    return datetime.strptime(data_manutencao, "%Y-%m-%d")


def listar_manutencoes():
    db = obter_database()
    manutencoes = list(
        db["MANUTENCAO"].find().sort(
            [("data_manutencao", -1), ("_id", -1)]
        )
    )
    ids_equipamentos = {item["id_equipamento"] for item in manutencoes}
    ids_tecnicos = {item["id_tecnico"] for item in manutencoes}
    equipamentos = {
        item["_id"]: item["nome"]
        for item in db["EQUIPAMENTO"].find(
            {"_id": {"$in": list(ids_equipamentos)}},
            {"nome": 1}
        )
    }
    tecnicos = {
        item["_id"]: item["nome"]
        for item in db["TECNICO"].find(
            {"_id": {"$in": list(ids_tecnicos)}},
            {"nome": 1}
        )
    }

    return [
        (
            item["_id"],
            item["id_equipamento"],
            equipamentos.get(item["id_equipamento"], "Equipamento ausente"),
            item["id_tecnico"],
            tecnicos.get(item["id_tecnico"], "Técnico ausente"),
            item["data_manutencao"],
            item["descricao"],
            para_decimal(item["custo"])
        )
        for item in manutencoes
    ]


def buscar_manutencao(id_manutencao):
    item = obter_database()["MANUTENCAO"].find_one({"_id": id_manutencao})
    if not item:
        return None

    return (
        item["_id"],
        item["id_equipamento"],
        item["id_tecnico"],
        item["data_manutencao"],
        item["descricao"],
        para_decimal(item["custo"])
    )


def _validar_referencias(db, id_equipamento, id_tecnico):
    if not db["EQUIPAMENTO"].find_one({"_id": id_equipamento}):
        raise ValueError("Equipamento informado não existe.")
    if not db["TECNICO"].find_one({"_id": id_tecnico}):
        raise ValueError("Técnico informado não existe.")


def cadastrar_manutencao(
    id_equipamento,
    id_tecnico,
    data_manutencao,
    descricao,
    custo
):
    db = obter_database()
    _validar_referencias(db, id_equipamento, id_tecnico)
    db["MANUTENCAO"].insert_one({
        "_id": proximo_id("MANUTENCAO"),
        "id_equipamento": id_equipamento,
        "id_tecnico": id_tecnico,
        "data_manutencao": _data(data_manutencao),
        "descricao": descricao,
        "custo": para_decimal128(custo)
    })


def atualizar_manutencao(
    id_manutencao,
    id_equipamento,
    id_tecnico,
    data_manutencao,
    descricao,
    custo
):
    db = obter_database()
    _validar_referencias(db, id_equipamento, id_tecnico)
    resultado = db["MANUTENCAO"].update_one(
        {"_id": id_manutencao},
        {"$set": {
            "id_equipamento": id_equipamento,
            "id_tecnico": id_tecnico,
            "data_manutencao": _data(data_manutencao),
            "descricao": descricao,
            "custo": para_decimal128(custo)
        }}
    )
    return resultado.matched_count


def excluir_manutencao(id_manutencao):
    resultado = obter_database()["MANUTENCAO"].delete_one(
        {"_id": id_manutencao}
    )
    return resultado.deleted_count
