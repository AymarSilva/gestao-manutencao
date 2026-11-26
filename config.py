
import os
ORACLE_USER = os.getenv("ORACLE_USER", "labdatabase")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "")
ORACLE_DSN = os.getenv("ORACLE_DSN", "localhost:1521/XEPDB1")
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DATABASE = os.getenv("MONGO_DATABASE", "gestao_manutencao")


def obter_conexao():
    """Abre uma conexão Oracle sob demanda, usada apenas na migração."""
    if not ORACLE_PASSWORD:
        raise RuntimeError(
            "Configure ORACLE_PASSWORD para executar a migração Oracle."
        )

    import oracledb

    return oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        dsn=ORACLE_DSN
    )
