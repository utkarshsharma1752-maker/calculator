import os
from flask import Flask, request, jsonify

# Initialize the Flask app
app = Flask(__name__)


# ── Home Route ──────────────────────────────────────────
@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Calculator API!"})


# ── Addition ─────────────────────────────────────────────
@app.route('/add', methods=['GET'])
def add():
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        result = a + b
        return jsonify({
            "operation": "addition",
            "a": a,
            "b": b,
            "result": result
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Please provide valid numbers for 'a' and 'b'"}), 400


# ── Subtraction ──────────────────────────────────────────
@app.route('/subtract', methods=['GET'])
def subtract():
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        result = a - b
        return jsonify({
            "operation": "subtraction",
            "a": a,
            "b": b,
            "result": result
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Please provide valid numbers for 'a' and 'b'"}), 400


# ── Multiplication ───────────────────────────────────────
@app.route('/multiply', methods=['GET'])
def multiply():
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        result = a * b
        return jsonify({
            "operation": "multiplication",
            "a": a,
            "b": b,
            "result": result
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Please provide valid numbers for 'a' and 'b'"}), 400


# ── Division ─────────────────────────────────────────────
@app.route('/divide', methods=['GET'])
def divide():
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        if b == 0:
            return jsonify({"error": "Cannot divide by zero"}), 400
        result = a / b
        return jsonify({
            "operation": "division",
            "a": a,
            "b": b,
            "result": result
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Please provide valid numbers for 'a' and 'b'"}), 400


# ── Run the App ──────────────────────────────────────────
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))