from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# Estado inicial do servidor
estado_servidor = {
    "ligado": False,
    "codigo": None
}

@app.route("/status", methods=["GET"])
def status():
    """Retorna o estado atual do servidor."""
    return jsonify(estado_servidor)

@app.route("/ligar", methods=["POST"])
def ligar():
    """Liga o servidor."""
    estado_servidor["ligado"] = True
    return jsonify({"mensagem": "Servidor ligado!", "estado": estado_servidor})

@app.route("/desligar", methods=["POST"])
def desligar():
    """Desliga o servidor."""
    estado_servidor["ligado"] = False
    return jsonify({"mensagem": "Servidor desligado!", "estado": estado_servidor})

@app.route("/enviar_codigo", methods=["POST"])
def enviar_codigo():
    """Envia ou atualiza o código do servidor."""
    data = request.json
    if not data or "codigo" not in data:
        return jsonify({"erro": "Envie o código no corpo da requisição"}), 400
    estado_servidor["codigo"] = data["codigo"]
    return jsonify({"mensagem": "Código enviado!", "estado": estado_servidor})

@app.route("/remover_codigo", methods=["POST"])
def remover_codigo():
    """Remove o código atual."""
    estado_servidor["codigo"] = None
    return jsonify({"mensagem": "Código removido!", "estado": estado_servidor})

if __name__ == "__main__":
    # Porta que o Render espera
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
