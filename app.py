import os
from datetime import datetime
from bson import ObjectId
from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

MONGODB_URI = os.getenv("MONGODB_URI", "")
MONGODB_DB = os.getenv("MONGODB_DB", "tutoria_digital")

client = None
db = None
colecao_individual = None
colecao_coletiva = None
mongo_status = "desconectado"

if MONGODB_URI:
    try:
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        db = client[MONGODB_DB]
        colecao_individual = db["tutoria_individual"]
        colecao_coletiva = db["tutoria_coletiva"]
        mongo_status = "conectado"
    except Exception as e:
        mongo_status = f"erro: {e}"


def serializar(doc):
    doc["_id"] = str(doc["_id"])
    return doc


@app.route("/")
def index():
    return render_template("index.html", mongo_status=mongo_status, mongo_db=MONGODB_DB)


@app.route("/api/status")
def status():
    return jsonify({"mongo_status": mongo_status, "mongo_db": MONGODB_DB})


@app.route("/api/tutoria/<tipo>", methods=["POST"])
def salvar_tutoria(tipo):
    if tipo not in ["individual", "coletiva"]:
        return jsonify({"erro": "Tipo inválido."}), 400
    if db is None:
        return jsonify({"erro": "MongoDB não conectado. Verifique MONGODB_URI e MONGODB_DB."}), 500

    dados = request.get_json(force=True)
    dados["tipo"] = tipo
    dados["criado_em"] = datetime.utcnow().isoformat()
    dados["atualizado_em"] = datetime.utcnow().isoformat()

    colecao = colecao_individual if tipo == "individual" else colecao_coletiva
    resultado = colecao.insert_one(dados)
    return jsonify({"ok": True, "id": str(resultado.inserted_id)})


@app.route("/api/tutoria/<tipo>", methods=["GET"])
def listar_tutoria(tipo):
    if tipo not in ["individual", "coletiva"]:
        return jsonify({"erro": "Tipo inválido."}), 400
    if db is None:
        return jsonify([])

    colecao = colecao_individual if tipo == "individual" else colecao_coletiva
    docs = [serializar(doc) for doc in colecao.find().sort("_id", -1).limit(100)]
    return jsonify(docs)


@app.route("/api/tutoria/<tipo>/<doc_id>", methods=["GET"])
def obter_tutoria(tipo, doc_id):
    if tipo not in ["individual", "coletiva"]:
        return jsonify({"erro": "Tipo inválido."}), 400
    if db is None:
        return jsonify({"erro": "MongoDB não conectado."}), 500

    colecao = colecao_individual if tipo == "individual" else colecao_coletiva
    doc = colecao.find_one({"_id": ObjectId(doc_id)})
    if not doc:
        return jsonify({"erro": "Registro não encontrado."}), 404
    return jsonify(serializar(doc))


if __name__ == "__main__":
    app.run(debug=True)
