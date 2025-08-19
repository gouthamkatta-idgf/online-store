from flask import Flask, jsonify

def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/products")
    def products():
        return jsonify([
            {"id": 1, "name": "Laptop", "price": 1000},
            {"id": 2, "name": "Mouse", "price": 50},
        ])

    return app
