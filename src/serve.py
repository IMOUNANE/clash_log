from flask import Flask, jsonify, request
import json
import os
from flask_cors import CORS
from flask_restx import  reqparse
from utils import apply_filters

app = Flask(__name__)
CORS(app, origins=["http://localhost:3000"])
DATA_DIR = "data"


parser = reqparse.RequestParser()
parser.add_argument("limit", type=int, help="Nombre maximum d'éléments")
parser.add_argument("orderby", type=str, help="Champ de tri")
parser.add_argument("order", type=str, choices=("asc", "desc"), default="asc")

def load_json_file(filename:str):
    file_path = os.path.join(DATA_DIR, filename)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except json.JSONDecodeError:
        return None

    return data
@app.route("/")
def battlelogs():
    data = load_json_file("battlelogs.json")
    if data is None:
        return jsonify({"error": "Data file not found"}), 404
    if len(request.args)>0:
        data= apply_filters(data, request.args)
    return jsonify(data)


@app.route("/ladder")
def ladder():
    data = load_json_file("battlelogs_ladder.json")
    if data is None:
        return jsonify({"error": "Data file not found"}), 404

    limit = request.args.get("limit", default=0, type=int)
    if isinstance(data, list) and limit > 0:
        data = data[:limit]

    return jsonify(data)

