from flask import Flask, render_template, send_from_directory, request, jsonify
from flask_cors import CORS
import random
import string
import os

# Get the directory where this script is located
base_dir = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__, 
            template_folder=base_dir,
            static_folder=base_dir)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Enable CORS for Vercel deployment
CORS(app)

RANDOM_CHARS = string.ascii_letters + string.digits


def encode_word(word):
    if len(word) < 1:
        return word
    shifted = word[1:] + word[0]
    start = ''.join(random.choices(RANDOM_CHARS, k=3))
    end = ''.join(random.choices(RANDOM_CHARS, k=3))
    return start + shifted + end


def decode_word(word):
    if len(word) <= 6:
        return word
    core = word[3:-3]
    return core[-1] + core[:-1]


def encode_sentence(sentence):
    return " ".join(encode_word(w) for w in sentence.split(" "))


def decode_sentence(sentence):
    return " ".join(decode_word(w) for w in sentence.split(" "))


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/style.css")
def serve_css():
    return send_from_directory(base_dir, "style.css")

@app.route("/static/<path:filename>")
def serve_static(filename):
    return send_from_directory(base_dir, filename)

# REST API endpoints for Vercel (replacing WebSocket)
@app.route("/api/encode", methods=["POST"])
def api_encode():
    try:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        result = encode_sentence(text)
        return jsonify({'result': result}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route("/api/decode", methods=["POST"])
def api_decode():
    try:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        result = decode_sentence(text)
        return jsonify({'result': result}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)