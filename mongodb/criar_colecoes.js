const nomes = ["EQUIPAMENTO", "TECNICO", "MANUTENCAO"];
const existentes = db.getCollectionNames();

for (const nome of nomes) {
    if (!existentes.includes(nome)) {
        db.createCollection(nome);
    }
}

db.EQUIPAMENTO.createIndex({ numero_serie: 1 }, { unique: true });
db.MANUTENCAO.createIndex({ id_equipamento: 1 });
db.MANUTENCAO.createIndex({ id_tecnico: 1 });
