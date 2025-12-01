from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

alerta = 0  # começa desligado

@app.get("/alerta")
def set_alerta():
    global alerta
    alerta = int(request.args.get("status", 0))
    print("Alerta atualizado para:", alerta)
    return "OK"

@app.get("/estado")
def get_estado():
    return jsonify(alerta=alerta)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
