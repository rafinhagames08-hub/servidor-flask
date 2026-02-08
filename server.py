from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# estado global
estado = "desligado"
codigo = ""

@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "estado": estado,
        "tem_codigo": bool(codigo)
    })

@app.route("/ligar", methods=["POST"])
def ligar():
    global estado
    estado = "ligado"
    return jsonify({"ok": True, "estado": estado})

@app.route("/desligar", methods=["POST"])
def desligar():
    global estado
    estado = "desligado"
    return jsonify({"ok": True, "estado": estado})

@app.route("/enviar", methods=["POST"])
def enviar():
    global codigo
    dados = request.get_json()
    if not dados or "codigo" not in dados:
        return jsonify({"ok": False, "erro": "codigo ausente"}), 400

    codigo = dados["codigo"]
    return jsonify({"ok": True, "mensagem": "codigo salvo"})

@app.route("/remover", methods=["POST"])
def remover():
    global codigo
    codigo = ""
    return jsonify({"ok": True, "mensagem": "codigo removido"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

