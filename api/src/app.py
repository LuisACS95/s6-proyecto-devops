import os
from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de Procedimientos Administrativos", "categoria": "Normativa", "version": "v2.1"},
    {"id": 2, "titulo": "Protocolo de Archivo y Registro", "categoria": "Operaciones", "version": "v1.4"},
    {"id": 3, "titulo": "Guia de Solicitudes Internas", "categoria": "Soporte", "version": "v3.0"},
]


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "api", "env": os.getenv("APP_ENV", "local")}), 200


@app.get("/api/documentos")
def listar_documentos():
    categoria = request.args.get("categoria")
    if categoria:
        filtrados = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()]
        return jsonify({"total": len(filtrados), "documentos": filtrados}), 200
    return jsonify({"total": len(DOCUMENTOS), "documentos": DOCUMENTOS}), 200


if __name__ == "__main__":
    puerto = int(os.getenv("API_PORT", "5000"))
    app.run(host="0.0.0.0", port=puerto)