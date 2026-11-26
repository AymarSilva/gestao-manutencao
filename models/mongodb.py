from decimal import Decimal

from bson.decimal128 import Decimal128
from pymongo import MongoClient, ReturnDocument

from config import MONGO_DATABASE, MONGO_URI


_cliente = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
_colecoes = ("EQUIPAMENTO", "TECNICO", "MANUTENCAO")


def obter_database():
    return _cliente[MONGO_DATABASE]


def inicializar_mongodb():
    db = obter_database()
    existentes = set(db.list_collection_names())

    for nome in _colecoes:
        if nome not in existentes:
            db.create_collection(nome)

    db["EQUIPAMENTO"].create_index("numero_serie", unique=True)
    db["MANUTENCAO"].create_index("id_equipamento")
    db["MANUTENCAO"].create_index("id_tecnico")
    return db


def proximo_id(nome_colecao):
    contador = obter_database()["_contadores"].find_one_and_update(
        {"_id": nome_colecao},
        {"$inc": {"valor": 1}},
        upsert=True,
        return_document=ReturnDocument.AFTER
    )
    return contador["valor"]


def sincronizar_contador(nome_colecao, maior_id):
    obter_database()["_contadores"].update_one(
        {"_id": nome_colecao},
        {"$max": {"valor": maior_id}},
        upsert=True
    )


def para_decimal128(valor):
    if isinstance(valor, Decimal128):
        return valor
    return Decimal128(valor if isinstance(valor, Decimal) else Decimal(str(valor)))


def para_decimal(valor):
    if isinstance(valor, Decimal128):
        return valor.to_decimal()
    return valor if isinstance(valor, Decimal) else Decimal(str(valor))
