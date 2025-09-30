from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "API funcionando!"

@app.route("/saudacao/<nome>")
def ola(nome):
    return jsonify({"mensagem": f"Olá, {nome}!"})

if __name__ == "__main__":
    app.run(debug=True)
