"""API REST de tarefas, com Flask e SQLite."""
import os
import sqlite3

from flask import Flask, g, jsonify, request


def criar_app(banco=None):
    app = Flask(__name__)
    app.json.ensure_ascii = False
    app.config["BANCO"] = banco or os.environ.get("BANCO", "tarefas.db")

    with sqlite3.connect(app.config["BANCO"]) as conexao:
        conexao.execute(
            "CREATE TABLE IF NOT EXISTS tarefas ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "tarefa TEXT NOT NULL, "
            "feita INTEGER NOT NULL DEFAULT 0)"
        )
    conexao.close()

    def abrir_banco():
        # Uma conexão por requisição, fechada em fechar_banco.
        if "banco" not in g:
            g.banco = sqlite3.connect(app.config["BANCO"])
            g.banco.row_factory = sqlite3.Row
        return g.banco

    @app.teardown_appcontext
    def fechar_banco(_erro):
        conexao = g.pop("banco", None)
        if conexao is not None:
            conexao.close()

    def buscar(tarefa_id):
        linha = abrir_banco().execute(
            "SELECT * FROM tarefas WHERE id = ?", (tarefa_id,)
        ).fetchone()
        return para_dict(linha) if linha else None

    @app.get("/")
    def home():
        return jsonify({"message": "Sistema de Tarefas API"})

    @app.get("/health")
    def health_check():
        return jsonify({"status": "OK", "service": "Sistema de Tarefas"})

    @app.get("/tarefas")
    def listar_tarefas():
        linhas = abrir_banco().execute("SELECT * FROM tarefas ORDER BY id")
        return jsonify([para_dict(linha) for linha in linhas])

    @app.post("/tarefas")
    def criar_tarefa():
        dados = request.get_json(silent=True)
        texto = dados.get("tarefa") if isinstance(dados, dict) else None
        if not isinstance(texto, str) or not texto.strip():
            return jsonify({"erro": "Informe o campo 'tarefa' com um texto."}), 400
        banco = abrir_banco()
        cursor = banco.execute(
            "INSERT INTO tarefas (tarefa) VALUES (?)", (texto.strip(),)
        )
        banco.commit()
        return jsonify(buscar(cursor.lastrowid)), 201

    @app.patch("/tarefas/<int:tarefa_id>")
    def atualizar_tarefa(tarefa_id):
        dados = request.get_json(silent=True)
        feita = dados.get("feita") if isinstance(dados, dict) else None
        if not isinstance(feita, bool):
            return jsonify({"erro": "Informe o campo 'feita' com true ou false."}), 400
        banco = abrir_banco()
        banco.execute("UPDATE tarefas SET feita = ? WHERE id = ?", (feita, tarefa_id))
        banco.commit()
        tarefa = buscar(tarefa_id)
        if tarefa is None:
            return jsonify({"erro": "Tarefa não encontrada."}), 404
        return jsonify(tarefa)

    @app.delete("/tarefas/<int:tarefa_id>")
    def excluir_tarefa(tarefa_id):
        banco = abrir_banco()
        cursor = banco.execute("DELETE FROM tarefas WHERE id = ?", (tarefa_id,))
        banco.commit()
        if cursor.rowcount == 0:
            return jsonify({"erro": "Tarefa não encontrada."}), 404
        return "", 204

    return app


def para_dict(linha):
    return {"id": linha["id"], "tarefa": linha["tarefa"], "feita": bool(linha["feita"])}


if __name__ == "__main__":
    criar_app().run(host="0.0.0.0", port=5000)
