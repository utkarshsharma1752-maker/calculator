import os
from flask import Flask, request, jsonify

# Initialize the Flask app
app = Flask(__name__)


# ── Home Route ──────────────────────────────────────────
@app.route('/')
def home():
    return '''
    <h1>Welcome to the Calculator API!</h1>
    <h3>Click any operation below to test:</h3>
    <ul>
        <li><a href="/add?a=10&b=5">Addition (10 + 5)</a></li>
        <li><a href="/subtract?a=10&b=3">Subtraction (10 - 3)</a></li>
        <li><a href="/multiply?a=4&b=7">Multiplication (4 x 7)</a></li>
        <li><a href="/divide?a=20&b=4">Division (20 / 4)</a></li>
    </ul>
    <p>To use your own numbers, change the values of a and b in the URL</p>
    '''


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
