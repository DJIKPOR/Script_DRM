import os
from flask import Flask, request, send_file, jsonify
from pdf_utils import generer_pdf_client

app = Flask(__name__)

@app.route("/generate-pdf", methods=["POST"])
def generate_pdf():
    data = request.json
    nom = data.get("nom")
    email = data.get("email")
    id_commande = data.get("id_commande")

    if not nom or not email or not id_commande:
        return jsonify({"error": "Données manquantes"}), 400

    try:
        pdf_path = generer_pdf_client(nom, email, id_commande)
        return send_file(pdf_path, as_attachment=True)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "API GameHackers DRM opérationnelle"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
