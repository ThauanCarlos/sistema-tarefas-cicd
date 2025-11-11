from flask import Flask, jsonify

app = Flask(__name__)

tarefas = [
    {"id": 1, "tarefa": "Estudar DevOps", "feita": False},
    {"id": 2, "tarefa": "Fazer pipeline CI/CD", "feita": True}
]

@app.route('/')
def home():
    return jsonify({"message": "Sistema de Tarefas API"})

@app.route('/tarefas')
def listar_tarefas():
    return jsonify(tarefas)

@app.route('/health')
def health_check():
    return jsonify({"status": "OK", "service": "Sistema de Tarefas"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)