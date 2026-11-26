from models.mongodb import para_decimal128


def converter_manutencao(linha):
    return {
        "_id": int(linha["id_manutencao"]),
        "id_equipamento": int(linha["id_equipamento"]),
        "id_tecnico": int(linha["id_tecnico"]),
        "data_manutencao": linha["data_manutencao"],
        "descricao": linha["descricao"],
        "custo": para_decimal128(linha["custo"])
    }
