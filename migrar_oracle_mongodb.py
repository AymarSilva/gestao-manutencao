from migracao.equipamento_migracao import converter_equipamento
from migracao.manutencao_migracao import converter_manutencao
from migracao.mongo_database import preparar_destino, substituir_documentos
from migracao.oracle_reader import ler_tabela
from migracao.tecnico_migracao import converter_tecnico


def migrar():
    print("Lendo registros do Oracle...")
    equipamentos = [
        converter_equipamento(item)
        for item in ler_tabela("EQUIPAMENTO")
    ]
    tecnicos = [
        converter_tecnico(item)
        for item in ler_tabela("TECNICO")
    ]
    manutencoes = [
        converter_manutencao(item)
        for item in ler_tabela("MANUTENCAO")
    ]

    ids_equipamentos = {item["_id"] for item in equipamentos}
    ids_tecnicos = {item["_id"] for item in tecnicos}
    referencias_invalidas = [
        item["_id"]
        for item in manutencoes
        if item["id_equipamento"] not in ids_equipamentos
        or item["id_tecnico"] not in ids_tecnicos
    ]
    if referencias_invalidas:
        raise ValueError(
            "A migração foi interrompida: há manutenções com referências "
            f"ausentes no Oracle: {referencias_invalidas}"
        )

    db = preparar_destino()
    totais = {
        "EQUIPAMENTO": substituir_documentos(
            db, "EQUIPAMENTO", equipamentos
        ),
        "TECNICO": substituir_documentos(db, "TECNICO", tecnicos),
        "MANUTENCAO": substituir_documentos(
            db, "MANUTENCAO", manutencoes
        )
    }

    print("Migração concluída; os documentos com o mesmo ID foram atualizados:")
    for nome_colecao, total in totais.items():
        print(f"- {nome_colecao}: {total} documento(s) sincronizado(s)")


if __name__ == "__main__":
    migrar()
