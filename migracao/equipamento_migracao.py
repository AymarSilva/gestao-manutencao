def converter_equipamento(linha):
    return {
        "_id": int(linha["id_equipamento"]),
        "nome": linha["nome"],
        "modelo": linha["modelo"],
        "numero_serie": linha["numero_serie"],
        "status": linha["status"]
    }
