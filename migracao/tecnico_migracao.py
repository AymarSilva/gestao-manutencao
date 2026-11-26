def converter_tecnico(linha):
    return {
        "_id": int(linha["id_tecnico"]),
        "nome": linha["nome"],
        "especialidade": linha["especialidade"]
    }
