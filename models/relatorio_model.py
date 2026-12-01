from bson.decimal128 import Decimal128

from models.mongodb import obter_database, para_decimal


def relatorio_custo_por_equipamento():
    db = obter_database()
    linhas = db["EQUIPAMENTO"].aggregate([
        {
            "$lookup": {
                "from": "MANUTENCAO",
                "localField": "_id",
                "foreignField": "id_equipamento",
                "as": "manutencoes"
            }
        },
        {
            "$unwind": {
                "path": "$manutencoes",
                "preserveNullAndEmptyArrays": True
            }
        },
        {
            "$group": {
                "_id": "$_id",
                "nome": {"$first": "$nome"},
                "quantidade": {
                    "$sum": {
                        "$cond": [
                            {
                                "$ifNull": [
                                    "$manutencoes._id",
                                    False
                                ]
                            },
                            1,
                            0
                        ]
                    }
                },
                "custo_total": {
                    "$sum": {
                        "$ifNull": [
                            "$manutencoes.custo",
                            Decimal128("0")
                        ]
                    }
                }
            }
        },
        {"$sort": {"custo_total": -1, "nome": 1}}
    ])

    return [
        (
            item["_id"],
            item["nome"],
            item["quantidade"],
            para_decimal(item["custo_total"])
        )
        for item in linhas
    ]


def relatorio_historico_manutencoes():
    linhas = obter_database()["MANUTENCAO"].aggregate([
        {
            "$lookup": {
                "from": "EQUIPAMENTO",
                "localField": "id_equipamento",
                "foreignField": "_id",
                "as": "equipamento"
            }
        },
        {"$unwind": "$equipamento"},
        {
            "$lookup": {
                "from": "TECNICO",
                "localField": "id_tecnico",
                "foreignField": "_id",
                "as": "tecnico"
            }
        },
        {"$unwind": "$tecnico"},
        {
            "$project": {
                "_id": 1,
                "data_manutencao": 1,
                "equipamento": "$equipamento.nome",
                "tecnico": "$tecnico.nome",
                "descricao": 1,
                "custo": 1
            }
        },
        {"$sort": {"data_manutencao": -1, "_id": -1}}
    ])

    return [
        (
            item["_id"],
            item["data_manutencao"],
            item["equipamento"],
            item["tecnico"],
            item["descricao"],
            para_decimal(item["custo"])
        )
        for item in linhas
    ]
