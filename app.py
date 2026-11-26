
import os

from flask import Flask, render_template
from models.mongodb import inicializar_mongodb, obter_database

from controllers.equipamento_controller import equipamento_bp
from controllers.tecnico_controller import tecnico_bp
from controllers.manutencao_controller import manutencao_bp
from controllers.relatorio_controller import relatorio_bp


app = Flask(__name__)
app.secret_key = os.getenv(
    "FLASK_SECRET_KEY", "chave-academica-gestao-manutencao"
)


@app.before_request
def preparar_banco_mongodb():
    if not app.config.get("MONGODB_PRONTO"):
        inicializar_mongodb()
        app.config["MONGODB_PRONTO"] = True


# REGISTRO DAS ROTAS
app.register_blueprint(equipamento_bp)
app.register_blueprint(tecnico_bp)
app.register_blueprint(manutencao_bp)
app.register_blueprint(relatorio_bp)


# PAINEL INICIAL
@app.route("/")
def inicio():
    db = obter_database()
    equipamentos = db["EQUIPAMENTO"].count_documents({})
    tecnicos = db["TECNICO"].count_documents({})
    manutencoes = db["MANUTENCAO"].count_documents({})

    return render_template(
        "index.html",
        equipamentos=equipamentos,
        tecnicos=tecnicos,
        manutencoes=manutencoes
    )


# MENU DE INSERÇÃO
@app.route("/inserir")
def inserir():
    return render_template("inserir.html")


# MENU DE REMOÇÃO
@app.route("/remover")
def remover():
    return render_template("remover.html")


# MENU DE ATUALIZAÇÃO
@app.route("/atualizar")
def atualizar():
    return render_template("atualizar.html")


# TELA DE ENCERRAMENTO
@app.route("/sair")
def sair():
    return render_template("sair.html")


if __name__ == "__main__":
    app.run(debug=True)
